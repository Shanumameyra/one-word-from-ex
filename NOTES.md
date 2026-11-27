# One Word From Your Ex — build notes

- Bounty: One Word From Your Ex ($2, winner takes all, 1st place only)
- Slug: u-brave-eagle-12-one-word-from-your-ex-cfd97ba2
- Account: @rapid-pika-70 (wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr)
- API verified 2026-11-27 12:20 WIB (05:20 UTC):
  - entryFeeUsd: null → FREE (entryFeesUsd "0.00", entryFeePayers 0)
  - publishedAt / opensAt: 2026-11-24T11:56:59Z (already passed before session start)
  - Session start: 2026-11-27 05:20:05 UTC / 12:20:05 WIB
  - Deadline: 2026-11-28T12:00:00Z = 28 Nov 2026 19:00 WIB
  - Reward: $2, rewards {1: 2}, pot $2
  - submissionCount at check: 3730 (blind bounty, no live leaderboard)
  - Judge: pairwise, z-ai/glm-5.3-flash; criteria in order: exactly one word
    an ex would use, funniest, stings with recognition, lands instantly,
    relatable. "A word that stings because it is true beats a word that
    only insults."
  - Gate: /output/entry.txt, UTF-8, 1–24 chars, not only whitespace.
  - Final heat: top 500 on dev board; blind rounds, final at deadline.
- Kit: ~/workspace/makefun/.tmp-bundle/kit-one-word-ex/
  (bundle_sha256 6c550988a1f1b1ea3afaf306c6a4d2fbd91a24d17fefbef38ff4d80288ad172d)
- Entrypoint output path (read from harness source before verifying):
  grader runs `python3 -P -s /bot/main.py` with no argv and sets
  MAKEFUN_OUTPUT_DIR to the output directory (/output in container).
  main.py honours argv[1], MAKEFUN_OUTPUT/OUTPUT_PATH/OUTPUT_FILE,
  then MAKEFUN_OUTPUT_DIR (directory → entry.txt), then /output/entry.txt.
- Entry word: "Refund" (6 bytes, no trailing newline, no punctuation).
  Chosen over Unfinished / Recalled / Beta / Demo: a return-for-refund
  lands instantly, is funny through the sharp turn (person as a defective
  purchase), stings with recognition, and is relatable — it is a verdict,
  not an insult. Not byte-identical to any visible submission
  ("Potential", "Practice", "Almost", "placeholder" seen in the API list)
  and not the sibling bounty word "Freemium" (different competition).
- Top-1 calibration (perintah Romi 25 Nov): bounty is blind, no leaderboard
  and no visible top 1 to compare against — judged honestly against the
  kit's judge brief (criteria above). "Refund" meets every criterion in
  the brief; no claim of a win is made. Field 3,730 entries for $2.
