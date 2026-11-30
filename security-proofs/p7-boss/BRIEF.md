# Brief: BOSS against ASVS 5.0.0, phase P7

You are one reader of phase P7 of the security proof plan (`plans/Proofs-Initial.md`, read it first, whole, with its
P1 to P6 bullets "as done"). For each ASVS 5.0.0 requirement in your units' CSVs
(`security-proofs/p1-matrix/asvs/<unit>.csv`, levels 1 and 2), decide BOSS's status and name the
evidence. BOSS is mr-moqui's business applications: the component repository `runtime/components/addon/mr-boss`
(Accounting, Commerce, Commons, Comms, Customer Service, Insights, Maintenance, Manufacturing, Marketing, People,
Products, Projects, Purchasing, Sales, Warehouse and the shared screens), with the Mantle services in
`runtime/components/addon/mr-mantle` behind it. Repository root: `<mr-moqui>`.

Read only. Do not build, run, test or start anything. Write only your fragment file.

## Sources

- The requirement text: your units' CSVs. CC BY-SA 4.0, kept in that ignored directory. **Never copy its words.**
- The framework's status of each requirement: its row in `docs/security/proofs/V*.md` (status, evidence, proof). Use
  that row's **Topic** cell as BOSS's topic, word for word, so the two matrices agree.
- PASS's matrix, the model for an application's matrix: `runtime/components/addon/mr-pass/docs/ASVS-Matrix.md`.
- What BOSS does: the map `docs/security/Attack-Surface-Apps-BOSS.md` (and the maps it links), the code of mr-boss and
  the mr-mantle services its screens call, mr-boss's tests (`test/`, `test/client/`, `test/acceptance/`).
- What is known to be wrong: the register, `plans/Security-Review.md` (area tables; Medium and Low entries in
  `plans/Security-Review-Medium.md` and `plans/Security-Review-Low.md`). BOSS's areas are mostly `SEC-BAP` (business
  apps) and `SEC-BOS`. A finding with status `fixed` is not a gap; one not fixed may be.

## Statuses

| Status | Use when |
| --- | --- |
| Inherited | The framework's status carries over and BOSS changes nothing. Evidence: `framework: <its status>`. |
| BOSS | BOSS's own code meets it (a requirement about the application's own business logic, data or flows). Name where. |
| Configuration | Met only when the operator sets something BOSS adds. Name the setting. |
| Gap | Not met today by BOSS's own code, or BOSS undoes what the framework meets. Name the register id or what you saw. |
| N/A | Does not apply to BOSS (say why). |

A requirement the framework leaves as *Application* is BOSS's to meet: its status is BOSS, Gap or N/A, never
Inherited. A requirement met only in part takes the status of the part not met, and the evidence says what is met.
Read the code before you write BOSS: a map sentence you did not check is marked `(map)`.

## Proof column

For a BOSS status: an existing mr-boss or mr-mantle test that shows it (a spec and the start of its feature name), or
`to write: black-box` (a client spec can show it) or `to write: in-process` (only a server spec or Rust test can).
For Inherited: `-` (the framework's proof stands). For the rest: `-`.

## Fragment

Write `security-proofs/p7-boss/<your units>.md` (for example `U1-U2.md`) with:

```
## MATRIX
| Requirement | L | Topic | Status | Evidence | Proof |
| --- | --- | --- | --- | --- | --- |
| v5.0.0-1.2.1 | 1 | <the framework row's Topic> | Inherited | framework: Gap | - |
...
## NOTES
(hard calls, assumptions, anything you could not read, findings not in the register)
```

One row for each requirement of your CSVs, in their order. `v5.0.0-` and the id without the `V`. Evidence is short:
a path with a function or a line, a register id, a few words, never a sentence of the standard.

## What you send back

Your final message: the fragment path, a count of each status, and the findings you saw that the register lacks.
Nothing else.
