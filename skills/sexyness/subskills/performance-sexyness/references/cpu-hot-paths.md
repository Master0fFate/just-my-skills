# CPU hot paths

Use this guide for a measured native/C++ hot path, not as a general rewrite plan.
First inspect the target language version, compiler, optimization and link flags,
platform, callers, ownership, and behavior. Examples use C++11 unless noted.

## Measurement gate

Record the optimized build, compiler and version, runtime, flags, CPU, workload,
input sizes and distributions, and protected correctness and resource budgets.
Profile first and name one hypothesis. Change one thing at a time.

Compare representative before and after runs with observable results so the
optimizer cannot elide the work. Repeat and interleave A/B runs where practical;
normalize by completed operation and report noise. Allocator, branch, and cache
counters can support a diagnosis when available, but do not prove a cause alone.
Measure p99 only with enough samples, and do not infer end-to-end tail latency
from microbenchmark averages. Preserve correctness and non-target budgets.
Revert wins that cannot be reproduced or matter only in an unrepresentative loop.

## Automatic storage and allocation

### Signal

Allocation profiles show frequent small, short-lived payload allocations in the
hot path, or allocator contention and bytes allocated explain material cost.
An allocator may already have fast paths; do not assume every heap operation
searches free lists. Measure rather than counting `new` expressions.

### Change

Prefer a bounded small local or `std::array` when the payload fits a known bound
and its lifetime belongs to the call. For variable-size payloads, consider an
owned reusable buffer, `reserve`, or a pool only when measurements justify it and
ownership, synchronization, and capacity limits are explicit.

For a fixed 16-byte little-endian wire payload, an owning `std::array` can replace
an allocating byte vector without adding a scratch-buffer copy:

```cpp
#include <array>
#include <cstddef>
#include <cstdint>

std::array<std::uint8_t, 16> encode_prices(std::uint64_t bid_ticks,
                                         std::uint64_t ask_ticks) {
    std::array<std::uint8_t, 16> frame;
    for (std::size_t i = 0; i < 8; ++i) {
        frame[i] = static_cast<std::uint8_t>(bid_ticks >> (8 * i));
        frame[i + 8] = static_cast<std::uint8_t>(ask_ticks >> (8 * i));
    }
    return frame;
}
```

This returns the complete encoded payload by value. Use the fixed-size
representation only where it preserves the serialization and caller contract.

### Constraints

Automatic storage duration is a lifetime rule, not a hardware-stack guarantee:
optimized objects can live in registers or disappear. A local `std::vector` or
`std::unique_ptr` wrapper does not place its separately allocated payload locally.
See [automatic storage duration](https://eel.is/c++draft/basic.stc.auto).

Keep RAII and smart pointers where ownership, escape, or asynchronous lifetime
requires them. Do not arbitrarily turn shared ownership into unique ownership,
return dangling references, put large input-sized buffers on the stack, or use
nonstandard VLAs or `alloca`. Construction, destruction, zeroing, stack probes,
and deep recursion can outweigh allocation savings or exceed thread stack limits.

### Verify or reject

Compare allocations and bytes per operation, peak per-thread stack use, and tail
latency under representative concurrency and nesting. Check lifetimes and failure
behavior. Reject if stack pressure, initialization, contention, or retained memory
makes the whole workload worse.

## Short-circuit ordering

### Signal

A hot condition has independent predicates with different cost and selectivity,
and profiles show material time in predicates that could be skipped.

### Change

Built-in `&&` skips its right operand when the left is false; built-in `||` skips
it when the left is true. Put a cheap, likely-to-decide predicate first only as a
starting heuristic. For stable independent costs and probabilities, compare:

- `E[A && B] = cA + pA * cB`; reversed: `cB + pB * cA`.
- `E[A || B] = cA + (1 - pA) * cB`; reversed: `cB + (1 - pB) * cA`.

Here `c` is predicate cost and `p` is its probability of being true. For an
illustrative, unmeasured `&&` case, let A cost 1 unit and pass 20% of the time;
B costs 4 units and passes 50%. A first costs 1.8 expected units, B first 4.5.
Real costs and probabilities can depend on input, cache state, and each other.

```cpp
#include <string>

bool accepts(const std::string& value) {
    return !value.empty() && value.size() <= 64 && value.front() == 'A';
}
```

The empty check protects `front()`; this is not permission to move it later.

### Constraints

Reorder only semantically independent predicates. Preserve null and bounds
guards, side effects, exceptions, volatile and atomic reads, diagnostics, and
validation precedence. Overloaded C++ logical operators evaluate both operands;
`&` and `|` are eager and are not short-circuit substitutes. See
[logical operators](https://en.cppreference.com/w/cpp/language/operator_logical.html).

### Verify or reject

Check results and observable behavior on valid, invalid, and boundary inputs.
Measure the whole condition with representative correlations and distributions;
reject a reorder if the gain vanishes or changes required behavior.

## Branch prediction

### Signal

A hot path has material branch misses and cycles per operation, especially when
realistic input changes make prediction difficult. Source branch count or nesting
alone is not evidence: predictable branches can skip expensive work.

### Change

First consider isolating a measured cold path, batching homogeneous work only
when required order is preserved, or using compiler optimization and PGO with a
representative profile. Try simple vectorizable arithmetic before bit hacks.
`[[likely]]` is a C++20 hint, not a fix; confirm compiler and flags support it.

Branchless code may compute both sides or lengthen dependency chains. Enum error
codes, tuple or pair results, and bit flags do not inherently reduce machine
branches. A ternary or `std::min` is not guaranteed to compile to a conditional
move. Misprediction discards speculative work; it does not necessarily cause an
instruction-cache miss. See Intel's [profile-guided optimization discussion](https://www.intel.com/content/www/us/en/developer/articles/technical/hwpgo.html).

### Constraints

Never force unsafe loads or divisions to execute. Preserve overflow and NaN
semantics, error behavior, and required constant-time or other security properties.
Moving work across a branch can change side effects and ordering even when the
result looks equivalent.

### Verify or reject

Inspect optimized generated assembly and compare cycles and branch misses per
unit of work, alongside elapsed time. Exercise realistic random, skewed, and
clustered inputs, including expensive skipped paths. Reject if extra work or a
longer dependency chain outweighs any reduction in misses.

## Static and dynamic polymorphism

### Signal

A genuinely hot dispatch boundary spends material time in indirect calls or
misses optimization opportunities, and concrete types are known at compile time.
Inspect release assembly first: known types, `final`, LTO, or PGO can let the
compiler devirtualize and inline an existing virtual call.

### Change

Choose the simplest suitable free function or template before CRTP or a more
elaborate interface. Concepts require C++20 and constrain interfaces; they do
not themselves remove runtime dispatch. A template can expose a known operation
at the call site, but inlining is not guaranteed.

```cpp
#include <cstddef>

template <class Transform>
void apply_batch(float* values, std::size_t size, Transform transform) {
    for (std::size_t i = 0; i < size; ++i) values[i] = transform(values[i]);
}

struct Scale {
    float factor;
    float operator()(float value) const { return value * factor; }
};

void scale(float* values, std::size_t size, float factor) {
    apply_batch(values, size, Scale{factor});
}
```

The caller supplies `size` valid elements. Where runtime selection is needed,
dispatch once per batch into a typed kernel instead of per item only if ordering,
state, and behavior remain equivalent.

### Constraints

Retain plugin, ABI, and runtime heterogeneous contracts where required. Template
instantiations can duplicate code, increase build time and binary size, and put
pressure on the instruction cache. Whole-program devirtualization depends on
class-hierarchy visibility and ABI/linkage constraints; see Clang's
[LTO visibility documentation](https://clang.llvm.org/docs/LTOVisibility.html).

### Verify or reject

Inspect optimized assembly for the actual call site and compare throughput,
latency, binary size, and build cost on representative type mixes. Check ABI and
behavior with existing callers. Reject if dispatch was already optimized away or
code growth and lost flexibility cost more than the measured gain.

## Cache warming

### Signal

Measured cold-start or after-idle latency is material and differs from
steady-state behavior. First improve working-set reuse and layout; warming is not
a substitute for a working set that does not fit or is repeatedly evicted.

### Change

Separate benchmark warmup from explicit, bounded production startup warmup or
first touch, and from ongoing background warming. Benchmark warmup helps reach a
chosen measurement state; it does not prove production warmup helps. Google
Benchmark documents [minimum warmup time, repetitions, random interleaving, and preventing optimization](https://google.github.io/benchmark/user_guide.html).

If production evidence supports it, run a representative non-mutating or
sandboxed path with bounded work and no live orders, messages, writes, or metrics
pollution. Never use dummy loops or volatile no-ops to pin caches: neither L1 nor
L2 residency is guaranteed. Optional prefetch must be measured and address valid
memory within its lifetime; it can waste bandwidth or evict useful data.

### Constraints

Warmup consumes startup time, CPU, energy, and bandwidth and can alter caches,
TLBs, predictors, and frequency without benefiting the next request. Ongoing
warming has continuing cost. Processor affinity, NUMA placement, and SMT changes
are explicit measured opt-ins subject to permissions and deployment limits; do
not silently alter system configuration.

### Verify or reject

Measure cold start, after-idle or burst, and steady state separately, including
warmup cost and competing workloads. Verify no real side effects or polluted
metrics. Reject if the benefit is inconsistent, shifts cost outside the measured
window, or harms startup, resources, or other workloads.

## Close the loop

Run the same correctness and protected-budget checks before and after each
candidate. Compare repeated, representative end-to-end results as well as the
hot-path measurement; counters and assembly explain a result, not its user impact.
Keep only reproducible improvements, and report the workload, uncertainty,
tradeoffs, and any unmeasured cases. Editing this guide measures no performance.
