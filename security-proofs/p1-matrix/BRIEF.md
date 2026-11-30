# Brief: the ASVS 5.0.0 responsibility matrix, phase P1

You are one reader of phase P1 of the security proof plan (`plans/Proofs-Initial.md`, read it first, whole). For each
ASVS 5.0.0 requirement in your unit's CSV (`security-proofs/p1-matrix/asvs/<unit>.csv`, levels 1 and 2
only), decide two statuses, one for the mr-moqui framework and one for PASS, and name the evidence. Repository root:
`<mr-moqui>`. Application components are separate repositories under
`runtime/components/addon/` (PASS is `mr-pass`, with the Mantle services in `mr-mantle` behind it).

Read only. Do not build, run, test or start anything. Write only your fragment file.

## Sources

- The requirement text: your unit's CSV. It is CC BY-SA 4.0 and stays in that ignored directory. **Never copy its
  words into your fragment.** The fragment states each requirement's topic in your own words, in at most ten words.
- What the framework does: the attack surface map files `docs/security/Attack-Surface-*.md` (an index is
  `docs/security/Attack-Surface.md`), the existing proofs `docs/security/Proof-Tests.md` and the client specs
  `runtime/components/base/framework/test/client/Security*.spec.js`, and the code. A map sentence is a lead; read the
  code it names before you mark a requirement Framework. If you rest a status on a map sentence you did not check in
  code, write `(map)` after the evidence.
- What is known to be wrong: the security review's register, `plans/Security-Review.md` (its area tables give every
  finding's id, title, severity and status; Medium and Low entries are in `plans/Security-Review-Medium.md` and
  `plans/Security-Review-Low.md`). A finding with status `fixed` is not a gap; one that is not fixed may be.
- PASS: `docs/security/Attack-Surface-Apps-PASS.md`, `-Apps-PASS-Commerce.md`, `-Apps-PASS-Forum-Smithy.md`, and
  `runtime/components/addon/mr-pass` with the `mr-mantle` services its operations reach.

## Statuses

Framework column:

| Status | Use when |
| --- | --- |
| Framework | The framework meets it by default, with no setting changed. Name the control (`path` and function or rule). |
| Configuration | It is met only when the deployer sets something. Name the conf selector (`webapp-list/webapp[webroot]@trusted-proxies`) or the operator step. |
| Application | It is the builder's to meet. Name the framework's tool for it (a validation, an authorization record, an escaping template), or "none". |
| Gap | The framework does not meet it today. Name the register id, a `known_gap_` test, or what you saw. |
| N/A | It does not apply to mr-moqui (say why: a technology it does not use). |

PASS column: `Inherited` (the framework's status carries over and PASS changes nothing), `PASS` (PASS's own code
meets it; name where), `Configuration`, `Gap`, `N/A`. A requirement about the builder's own business logic is `PASS`
or `Gap` for PASS, since PASS is an application.

A requirement can be partly met. Give the status of the weakest part and say what is met in the evidence.

## Proof column

For a Framework or PASS status: the existing proof that shows it (a client spec feature by its spec and the start of
its name, or a Rust test by name), or `to write: black-box` (a client spec can show it from outside) or `to write:
in-process` (only a Rust test or framework spec can see it). For the other statuses: `-`.

## Fragment

Write `security-proofs/p1-matrix/<unit>.md` with:

```
## MATRIX
| Requirement | L | Topic | Framework | Framework evidence | PASS | PASS evidence | Proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v5.0.0-6.2.1 | 1 | Minimum password length | Framework | `password.rs` `validate_password` min 12 (conf `user-facade/password@min-length`) | Inherited | framework | SecurityAuthn "A07: short password ..." |
...
## NOTES
(requirements that were hard to classify and why; assumptions; anything you could not read)
```

- One row for each requirement of your CSV, in its order. The Requirement cell is `v5.0.0-` and the id without the
  `V` (`V6.2.1` is `v5.0.0-6.2.1`). L is the CSV's level.
- Evidence is short: a path with a function or a line, a selector, a register id, a few words. No sentences from the
  standard.
- Be plain about uncertainty: a status you are not sure of says so in its evidence (`likely`, `not read`).

## What you send back

Your final message: the fragment path, and a count of each status in each column. Nothing else.
