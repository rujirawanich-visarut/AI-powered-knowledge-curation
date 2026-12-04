<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
# Architecture and decisions

One companion, Polymath primary substrate, shared evidence discipline and six bounded supporting capabilities. Curation is the product's core responsibility, not a compulsory classification gateway for every utterance.

```mermaid
flowchart TD
    U[Current request and supplied material] --> P[Polymath curation core]
    P --> D[Direct help when sufficient]
    P --> I[Read compare challenge when useful]
    I --> A[Smallest useful artifact]
    A --> R[Scoped inspection or review preparation]
    R --> H[User or actual responsible reviewer]
    H --> V[Proposed revision and defined reuse]
    V --> I
```

This is a responsibility map, not an executable loop. A Case Note or Learning Questions can finish the job. KC does not automatically advance to PROC. Review, observation, currency, reuse and approval do not advance in one state machine.

Adopted from the proposed governance architecture: provenance/context, evidence relationships with a basis, meaningful human review, scoped revision and status-aware consumption. Adjusted: no mandatory knowledge-object registry; no Approved Rule claim class; no blanket material-change queue; no graph database or automatic source-of-record update. Different periods/denominators may be incomparable rather than contradictory.

The governance plane is shared guidance plus real host controls. Schema/byte checks can be deterministic; semantic fidelity and authority authentication are not proved by them. A source missing provenance stays unanchored without silently changing its meaning. An authority-map correction changes representation, not permissions. Retention is bounded by the task/privacy scope, not a mandate to store all histories forever.

Source, interpreted and proposed are representation types. Six claim bases are retained from the operating reference. Other status dimensions remain independent. Refer to core/ for runtime detail instead of maintaining a second full instruction body here.
