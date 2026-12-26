# Gauntlet Loop

Follow the shared operating rules, subagent guardrails (model/effort inheritance,
no recursive invocation or nested spawning, concurrency/resource limits, and
isolated single-writer edits), evidence rules, work records, and reporting
standards in [SKILL.md](../SKILL.md).

## Set the bar

Use the supplied benchmark or choose an inspectable real-world reference that
fits the task. Record its source, the conditions for a fair comparison, and
observable pass criteria drawn from the reference and the user's requirements.
Compare only what matters to the task. Keep the benchmark and bar stable across
repairs. If a necessary reference is unavailable, report the gap rather than
inventing one or claiming parity.

Split the deliverable into small, dependency-ordered slices that can each be
checked on their own. Unless the user specifies otherwise, allow up to two
repairs per slice and two for the integrated result. Respect tighter time,
tool, and approval limits.

## Build, compare, repair

1. Give the builder one slice, its dependencies, the benchmark and checks, and
   the authorized edit scope. Use a single writer per slice. Produce something
   the critic can inspect or exercise, not a plan for what to build.
2. Send the actual result to a separate critic in a fresh context, with the
   benchmark, acceptance criteria, and inputs or access needed to run the
   checks. Withhold builder notes, author claims, and earlier verdicts. The
   critic must not edit the deliverable.
3. Have the critic compare the result and reference under the agreed conditions.
   Return `pass`, `fail`, or `blocked` with evidence for each required check.
   For a gap, name the failed or untested criterion, what was observed, and
   what would clear it. A score or an impression cannot stand in for evidence.
4. On failure, give the supported findings to the builder. Repair the same
   slice, recheck affected behavior, then send the revision to a fresh critic
   with the same benchmark and criteria. Advance only after a pass. If a check
   is blocked, seek the missing evidence only within authorized scope.

Use real subagents when the host supports them, applying the shared subagent
guardrails from `SKILL.md`. The lead can build a slice, but cannot be its blind
critic. If there is no isolated reviewer, run the available objective checks
and label any same-context critique as self-review. Do not count it as a blind
pass.

## Finish

Once the slices pass, have a fresh critic check the integrated result against
the original requirements and benchmark. Recheck regressions from joining the
slices; their individual passes do not prove the whole works. Repair and
recheck within the integration limit.

Stop when the integrated result passes, a blocker cannot be resolved within
scope, the limit is reached, or the user stops the run. Return the best usable
result and report what passed, what remains unaccepted, and whether the review
was actually blind.
