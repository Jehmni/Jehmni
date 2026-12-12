[Labs](README.md) / Specification

# What should a reviewer be able to reproduce?

An engineer should be able to challenge the behaviour of a release check and a rules engine on a clean laptop, without asking for access to a company account. Each exercise has one command that succeeds and a change that exposes the design constraint.

## 01 · Replay recorded answers

**User story.** A reviewer sees identical scores for two releases. They need to find out whether any previously correct answer changed before approving the candidate.

**Input contract.** Read one JSON object with three arrays named `cases`, `baseline` and `candidate`. Each array has a unique non-empty string ID per row. Cases include a human-readable question and an integer reference. Responses supply an integer answer. The scorer treats a missing answer, a boolean or a string as incorrect.

**Algorithm.** Validate and index all rows. Reject unequal ID sets. Sort by ID, score each run, and mark a regression for a pass followed by a failure. Fingerprint the reference set independently of row order. Require all mandatory cases to pass.

**Decision record.** A single average is convenient for a dashboard. It loses the identity of individual failures. Preserve per-case comparisons and expose the total as a summary. Keep fixture creation separate from scoring so reruns need no provider.

**Acceptance.** The failing fixture exits 1 and identifies case B. The corrected fixture exits 0. Reordering answers has no effect. Duplicate or missing identifiers prevent a pass.

[Run replay](evaluation/README.md)

## 02 · Preserve a decision across policy changes

**User story.** An operator needs to explain an old routing decision after the locker weight limit changes. The explanation service may be offline.

**Input contract.** A positive integer weight in grams and an explicit, known policy version. Record the inputs, applicable limit, selected route and a stable reason code. Reject an unsupported version rather than substituting a default.

**Algorithm.** Select the threshold by version. An exact match goes to a locker. Record the result before attempting to explain it. Replay recomputes the record and compares every field.

**Decision record.** A single mutable threshold would simplify configuration and make history ambiguous. Keep previous versions available. Model commentary is optional and cannot write to the decision object.

**Acceptance.** A 1,750 g parcel takes different routes under v1 and v2. Replaying v1 returns the original decision. A modified route fails verification. A commentary timeout leaves the route intact.

[Run the rules engine](decisions/README.md)
