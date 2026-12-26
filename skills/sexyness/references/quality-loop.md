# Evidence and stopping rules

Use this reference for substantial work, reusable artifacts, or requested
iteration. Reuse the brief and known domain conventions. Do not add approval
steps, tracker files, or a second plan merely to use this reference.

## Bind evidence before editing

For each material acceptance criterion and protected invariant, choose a
concrete evidence method before making changes. Establish a baseline when
claiming an improvement over the original. Use the selected playbooks for specific methods and status vocabulary. The
optional [UI review report](../assets/ui-review-report.md) collects findings,
conditions, and rechecks when a UI task needs a durable handoff.

When playbooks are combined, keep one acceptance set. Order work by dependency
and note which later changes could invalidate earlier evidence. A passing check
only supports the version and conditions actually checked.

## Iterate on evidence

Address the root cause and actual blockers before cosmetics, without widening
the authorized scope. Group related changes, then verify the resulting surface
coherently. After a failure or material revision, rerun affected checks and
recheck evidence invalidated by the change. Fix demonstrated failures rather
than repeating unchanged checks; no pass quota or new-test requirement applies.

Distinguish observed passes and failures from blocked or unassessed criteria.
A change is not verification. If a tool is unavailable, narrower inspection may
support an inspection claim, but cannot replace missing runtime, visual, or
conformance proof. Preserve read-only checks for review-only work and respect
the authority governing all actions.

Stop when material criteria pass and no next change is justified. If a blocker
or time budget prevents that, disclose the incomplete evidence and its impact;
do not describe the work as successfully completed. For a read-only review,
completion means supported findings and explicit coverage, not making the
reviewed artifact pass. Keep its failures distinct from unfinished review work.

## Rank findings by impact

Order findings by user impact rather than averaging them into a score:

- **Blocker:** prevents task completion, risks data loss or unintended consequential action, breaks keyboard or assistive access, or hides failure.
- **High friction:** forces workarounds, misleads about state or consequences, fails contrast or reflow on primary content, or breaks recovery.
- **Moderate friction:** slows scanning or secondary tasks, introduces inconsistent states, or degrades edge-case data without blocking completion.
- **Minor:** cosmetic or wording polish that does not affect comprehension, access, or task completion.

## Example

For search, require both current results after rapid input and retained keyboard
focus. Before editing, choose a real interaction with an older response arriving
after a newer one, and observe focus through the update. If stale results are
fixed but focus is lost, the shared acceptance set still fails: correct the
focus regression and rerun both checks. Stop when both pass and no further
in-scope change is justified; if the interaction cannot run, report that limit.
