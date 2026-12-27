# Requirements and challenge traceability

> The table below records the initial planning state. See the [Week 1 audit](week-1-review.md) for current documentation and proof. For current challenge readiness use the [acceptance gate](../evidence/phase-01/gate.md). Local speech tests leave the packaged discussion, consent and novice setup requirements open.

Sources checked via read-only web access on 2026-12-26: [challenge](https://makerfaire.in/makewithmakey/challenges/1), [sprint guide](https://makerfaire.in/makewithmakey/guide), [program overview](https://makerfaire.in/makewithmakey), [submission entry](https://makerfaire.in/makewithmakey/submit). No account interaction or submission occurred. The matching organizer page confirms the supplied brief. The guide explicitly gives the year: **20 January 2027, 23:59 IST** (18:29 UTC), resolving the starter's inference.

| Requirement | Planned gate and evidence | Current fulfillment |
| --- | --- | --- |
| Real discussion, at least 120 seconds, several speakers, readable record | 03 recording integrity; 04 transcript/export; 06 packaged real discussion and human review | Unimplemented; use 3+ consenting speakers as our conservative interpretation |
| Installable finished tool | 02 shell; 05 packages/normal-user installs; 07 reliability; 10 release | Unimplemented |
| Nontechnical setup under five minutes | 05 instructions; 06 independently timed novice test including provisioning scope | Unmeasured; developer setup is not evidence |
| All participants agree and can see capture is active | 03 consent state machine/visible timer/stop; 06 participant-present test; 07 failure checks | Unimplemented; consent to publication is separate |
| Offline processing | Product P1 priority; 04/06 disconnected record-to-export after provisioning | Unimplemented; no zero-internet install claim |
| Malayalam, English and code switching | 01 Small vs Large V3 Turbo Q5 with identical authorized fixtures/manual references; 04 original-script UI output | Exact source candidates/expected hashes declared; no local weights, native build or speech evaluation. See phase-01-feasibility.md |
| Speaker labels, optional Manglish representation | Optional 08 with reference evaluation and editable uncertain labels | NOT_STARTED; preserve original text |
| Host-controlled transcript sharing (owner requirement) | Required 07A, only after 00–07 pass: embedded Rust/Axum candidate, code/local URL/QR, approved read-only browser view/download, expiry, rate limits, revocation, same-Wi-Fi offline operation | Specified in [lan-sharing.md](lan-sharing.md); SH-01–SH-11 unrun; no implementation |
| Optional online sharing | Future extension with separate architecture/approval; never a LAN prerequisite | No implementation/provider selected |
| Notes and explicit publishing | Optional 09; review grounded claims/destination and consent | NOT_STARTED; no automatic cloud sharing |

## Submission preparation for Phase 10

The guide requires a reproducible public GitHub project with an open code license (MIT or Apache-2.0), credited reuse and AI disclosure, project/team information, explanation/diagram, build steps, evidence, lessons, a 60–120 second demo and at least three photos. It asks for costs; hardware-specific BOM/design requirements may be inapplicable to software. Document actual software/hardware costs and clarify screenshot/photo and software-only BOM expectations before release. A short edited demo does not replace the full private 120+ second conversation evidence. Do not fabricate costs or photos.

Registration and submission need sign-in. The inspected submission page only exposes its sign-in step publicly, so authenticated fields, upload availability, team registration and feature/publicity choices remain unverified. Keep reviewer-only recordings private, get publication permission, and select the project license before public release. Recheck organizer requirements before Phase 10; owner approves and submits. No license, account, registration, hosting or submission was created here.

Judging weights from the guide: brief/functionality 25%, usable completeness 25%, documentation 20%, local usefulness 20%, creativity 10%. Phase priorities already favor consent, functioning recording, offline multilingual processing and packaging. No scope expansion or gate waiver follows from the rubric.

Outstanding risks: authenticated submission checklist, software-only photo/cost interpretation, provisional project-name clearance, Windows runtime access, missing CMake/native engine prerequisites, model/third-party redistribution review, and signing/hosting decisions. Preserve P0 acceptance and owner review even under deadline pressure.

Phase 00 revalidation: official challenge/guide and Tauri prerequisite pages were revisited on 2026-12-26; brief/deadline remain consistent. The owner-added LAN requirement is separate from the organizer brief and adds required Phase 07A (10 required phases total), with no waiver of existing P0 gates.
