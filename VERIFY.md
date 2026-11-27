# VERIFY — One Word From Your Ex

- Entry word: `Refund` — 6 bytes, no trailing newline, no punctuation.
- Gate check: UTF-8, 6 chars (1–24), not whitespace-only, exactly one word — PASS.
- Fresh run 1: `MAKEFUN_OUTPUT_DIR=/tmp/verify-one-word-ex python3 main.py`
  → exit 0, `/tmp/verify-one-word-ex/entry.txt` = `Refund` (6 bytes),
  byte-identical to repo `entry.txt` (cmp PASS).
- Fresh run 2 (determinism): `MAKEFUN_OUTPUT_DIR=/tmp/verify-one-word-ex2`
  → exit 0, byte-identical to run 1 (cmp PASS).
- Read-only simulation: repo copy chmod a-w, run with
  `MAKEFUN_OUTPUT_DIR=/tmp/ro-sim-one-word-ex/out` → exit 0,
  `entry.txt` byte-identical to fresh run (cmp PASS). The local-copy
  write fails silently inside `try/except OSError` as designed; the
  harness output write happens first and succeeds.
- Output path mechanism verified from harness source before testing:
  grader runs `python3 -P -s /bot/main.py` (no argv) with
  `MAKEFUN_OUTPUT_DIR` set to the output directory; main.py honours
  argv[1], MAKEFUN_OUTPUT/OUTPUT_PATH/OUTPUT_FILE, then
  MAKEFUN_OUTPUT_DIR, then /output/entry.txt.
- main.py written in 2 assistant messages (write + edit) — thinking_revised.
- Verified: 2026-11-27 12:21 WIB.
