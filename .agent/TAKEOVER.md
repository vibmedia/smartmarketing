# smartmarketing: what it takes over from the old build

Written by anythingharness (`ah takeover --apply`, from `suites/smartsite/takeover.json`). Each row moves in this part's own build: a story, the move with its undo in `.agent/ledger.jsonl`, the check green, then the old copy is retired (digest, then delete). Until then the old copy keeps running where it is.

| Kind | Asset | Taken from (retiring, read only for the move) | State | Note |
|---|---|---|---|---|
| command | `/marketing` | taken from `/data/nara/.agent/workflows/marketing.md` | to move |  |
| pipeline | `marketing` | taken from `/data/nara/.agent/config/pipelines.json` | to move |  |
| tool | `mediagini` | taken from `/data/nara/tools/mediagini` | to move |  |
| tool | `shots` | taken from `/data/nara/tools/shots` | to move |  |
| tool | `social-planner` | taken from `/data/nara/tools/social-planner` | to move |  |
| workflow | `ab-test` | taken from `/data/nara/.agent/workflows/library/ab-test.py` | to move |  |
| workflow | `brand-lane` | taken from `/data/nara/.agent/workflows/library/brand-lane.md` | to move |  |
