# Resume Vartha · HND-0053

**Continue in this working folder on this Mac.** Mixed 5 and its tests are uncommitted changes after `fc973ef`. A fresh clone would omit them. Preserve ignored models, caches, all installed apps and unsaved work.

## Paste into the next session

> Continue Vartha Phase 01 in /Users/nihalt/Documents/projects/vartha. Start with RESUME.md and AGENTS.md. Read CODEX.md, PROGRESS.md, DECISIONS.md, CHANGELOG.md and the latest HANDOFF.md entry (HND-0053 at transfer). Verify Git, preserve local changes and append a receipt. Fix the mixed Malayalam + English word split at 35.76 seconds in the existing 42.453-second sample. Compare against Mixed 5 offline, protect both single-language modes and keep private speech out of training and Git. Stop at the Phase 01 gate.

## Verify before editing

```sh
cd /Users/nihalt/Documents/projects/vartha
git status --short --branch -uall
git log -2 --oneline
tail -22 HANDOFF.md
ls -ld "$HOME/Applications/Vartha Mixed 5.app" "dist/Vartha Mixed 5.app" .cache/readtake .cache/edge.py private/phase-01/edge-check.json
sed -n '36,110p' tools/mac/worker.py
```

Expected branch `main`, HEAD `fc973ef`. Reconcile any changes before editing. No reset, cleanup or overwrite of the installed apps. The local app runs independently of source changes.

## Next experiment

1. **Unfinished** · Mixed 5 split an English word from its Malayalam suffix at 35.76 s. The next section starts with a dependent Malayalam vowel sign. This was observed with Spelling on, Extra review and Tuned Malayalam off. The owner reports strong standalone modes and omissions in mixed speech. Keep their draft intact. Do not press Clear, Run again or close an open take.
2. Inspect the ignored local diagnostic `.cache/edge.py` and existing private results. The native reader in `.cache/ReadTake.swift` matches the app. It decoded the existing sample locally with cuts at 12.78, 23.32 and 35.76 seconds. The ±5 s reading kept the word together, while ±3 s disagreed. The probe overwrites its result if repeated. Use a new private destination for any new probe. Keep audio, drafts and paths containing private information out of public logs.
3. Start with [sections and transcribe](tools/mac/worker.py#L36) and [draft assembly](tools/mac/Vartha.swift#L93). Test a bounded overlapping decode for suspect cuts, using agreement on surrounding words before altering either side. Preserve both originals for review if uncertain. Check for lost or duplicated words, unsupported script changes, leading combining marks, timestamps, replay and edit/undo safety. No hard-coded sample fixes. This is a proposed experiment, not implemented.
4. Follow [offline checks](docs/mac-evaluation.md) and compare to the installed Mixed 5 baseline. Use independent human references before claiming conversational accuracy. Public mixed pairs 0–83 are used. Keep the [user README](README.md) accurate if the build name changes.

[Phase 01 is blocked](evidence/phase-01/gate.md). Phase 00 passed. Required 1/10, optional 0/2. No Phase 02, release, upload or push authorized. No verified 90% result.
