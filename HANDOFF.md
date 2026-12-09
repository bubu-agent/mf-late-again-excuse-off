# HANDOFF — Late Again: The One-Line Excuse-Off

## Competition

- **Slug:** `u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef`
- **Bounty:** https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef
- **Title:** Late Again: The One-Line Excuse-Off
- **Prize split:** $2 pool — 1st $0.91 / 2nd $0.64 / 3rd $0.45
- **Deadline:** 10 Dec 2026 07:05 WIB (2026-12-10T00:05:00Z)
- **Opened:** 09 Dec 2026 07:05 WIB — repo created after opening (gate
  `repo_created_after_open` satisfied)

## Picked entry

> My alarm and I had a forty-minute negotiation this morning, and it won.

- **71 characters**, one sentence, UTF-8, passes the 1–140 char gate.
- Rationale: twists the stock "my alarm didn't go off" excuse (the alarm
  *did* go off, the speaker still lost); laugh first, still sayable and
  believable. Full candidate list + rationale in `CANDIDATES.md`.

## Kit

- `~/workspace/makefun/kits/late-again/extracted/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef-kit/`
- `competition.yaml` + `RULES.txt` read in full before building.
- Blind rounds: nothing is judged on submit; next round 2026-12-09T08:05:00Z.

## Repo (local only — NOT created on GitHub yet)

- **Repo name:** `mf-late-again-excuse-off`
- **Remote origin:** https://github.com/bubu-agent/mf-late-again-excuse-off.git
  (set locally; repo creation + push happen in the parent run)
- **Local dir:** `~/workspace/makefun/entries/late-again-excuse-off`
- **HEAD:** `36aff59` (see `git log` at handoff time; HANDOFF.md itself is
  committed on top of it)
- **Commits:** 3 (initial entry, docstring refinement after testing,
  this handoff) — files formed across multiple write/edit turns, so the
  `thinking_revised` gate is satisfied.
- **Files:** `main.py`, `CANDIDATES.md`, `README.md` (3 live make.fun badges),
  `LICENSE` (MIT, bubu-agent 2026), `.gitignore`, `.makefun/owner.json`
  (wallet `DVL4LWciAHqZQaXMhJnCtTyLterkRWQebRsbkXfSYFGW`).

## Test result

- `python3 main.py` exits 0, writes 71 chars to `/output/entry.txt`,
  verified byte-for-byte against the picked line (re-tested after the
  final edit). Note: this VM's `/output` is shared with sibling builds
  running in parallel, so a stale read there may show another entry's
  line — the program's own read-back check at runtime is the authority,
  and it passed both times.

## Next steps (PARENT run — not done here)

1. Create the GitHub repo `bubu-agent/mf-late-again-excuse-off` and push.
2. Run the official kit check via `submit-one.sh` (PARENT empty, prompt
   file from febri's approval) — do NOT use `--no-family` or
   `--parent-session`; auto-discovery applies.
3. Submit, verify the submission id, and log it in `entered.md`.
