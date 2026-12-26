# Example excerpt — Shared-Document Search Tool

> **Example only:** Illustrates structure, not a recommendation to build this specific software.  
> **Status:** pending — entire architecture is proposed; no code exists.

## Project anatomy

```text
SEARCH EXPERIENCE                         [PROPOSED]
├── User surface
│   ├── Search and results
│   └── Loading, errors and empty states
├── Ingestion boundary
│   ├── Read permitted sources
│   └── Normalize and index content
├── Retrieval boundary
│   ├── Query and ranking
│   └── Source-backed result detail
└── Operations
    ├── Permission checks
    ├── Logging and tests
    └── Deployment and updates
```

## Proposed artifact tree

```text
project/                                  [PROPOSED]
├── docs/
│   ├── MASTER_PLAN.md
│   ├── decisions.md
│   └── interface-contracts.md
├── src/
│   ├── ingestion/
│   ├── retrieval/
│   └── ui/
├── tests/
│   ├── fixtures/
│   └── end-to-end/
└── operations/
    └── runbook.md
```

## Work breakdown

```text
PROJECT WORK                              [PROPOSED]
├── WP-01 Define allowed sources and rules
├── WP-02 Prove one full search result
│   ├── WP-02.01 Ingest one permitted document
│   ├── WP-02.02 Find it with a query
│   └── WP-02.03 Open the original source
├── WP-03 Generalize ingestion and search
└── WP-04 Verify security, quality and release
```

### WP-02 — First search result

**Inputs:** Sample document and permission constraints.  
**Outputs:** Query returns source-backed result.  
**Owner:** Unassigned (role: search engineer).  
**Boundary:** Proves one document type only; not a full indexing system.  
**Depends on:** WP-01 permission decision.

- [ ] Place one authorized sample document in the test fixture directory.
- [ ] Implement a minimal importer for this one document type.
- [ ] Query one known phrase and display the matching source location.
  - [ ] Verify that the correct document is returned.
  - [ ] Reject an unauthorized source and record test results.

**Done when:** Repeating the test yields a traceable authorized result and no unauthorized content.

## Dependencies

```text
Permission rules → Sample fixture → Minimal ingest → Query result → Permission test
```

**Why this is structured well:** Architecture represents responsibilities, paths represent files, work packages represent tasks, and the gate represents proof. None of these diagrams tries to replace the others.
