# smartmarketing: what it takes over from the old build

Written by anythingharness (`ah takeover --apply`, from `suites/smartsite/takeover.json`).

**Held until Vibhor asks** (2 Jan 2027: "make sure they just dont go i will process them sepratly untile i aske it too"). Nothing here is moved, copied, changed, switched off or deleted by an agent. The old copy keeps running where it is. A row moves only after Vibhor asks for that one asset by name (a row in anythingharness `.agent/takeover-approvals.jsonl`); then it is this part's own story, with its undo in `.agent/ledger.jsonl`.

| Kind | Asset | Taken from (retiring, read only for the move) | State | Note |
|---|---|---|---|---|
| command | `/marketing` | taken from `/data/nara/.agent/workflows/marketing.md` | held: waits for Vibhor |  |
| pipeline | `marketing` | taken from `/data/nara/.agent/config/pipelines.json` | held: waits for Vibhor |  |
| tool | `mediagini` | taken from `/data/nara/tools/mediagini` | held: waits for Vibhor |  |
| tool | `shots` | taken from `/data/nara/tools/shots` | held: waits for Vibhor |  |
| tool | `social-planner` | taken from `/data/nara/tools/social-planner` | held: waits for Vibhor |  |
| workflow | `ab-test` | taken from `/data/nara/.agent/workflows/library/ab-test.py` | held: waits for Vibhor |  |
| workflow | `brand-lane` | taken from `/data/nara/.agent/workflows/library/brand-lane.md` | held: waits for Vibhor |  |
