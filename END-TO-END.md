# smartmarketing: end to end

Everything about this repo in one file: what it is for, where it sits, what is proven and how, what is open, what it
takes over, its data, events, checks, skills and rules. Collected 2027-01-02 by script from git, the gate, the stories and
the catalogue file; the work list is in `.agent/telos.md`.

## At a glance

- **Job:** Run a brand's marketing from level L0 to L6 with psychology behind each step, and hand the work to smartweb, smartads and smartseo.
- **Department:** Vani (CMO).
- **State:** setup only: harness, no product code yet; 0 main source files, 0 test classes, 0 migrations, 1 stories with 2 test cases, 0 masters.
- **Proven:** 0 parts, each with its proof below.
- **Next:** MKT-01, system design: levels L0-L6 per brand, psychology per step, hand-off to web, ads, seo by event.

```mermaid
flowchart LR
  C["smartcore (hub)"] <-->|"API and events"| X["smartmarketing"]
  X --> samrtweb["samrtweb"]
  X --> smartads["smartads"]
  X --> smartseo["smartseo"]
  AH["anythingharness"] -. "checks" .-> X
```

## 1. Its job and boundary

| | |
|---|---|
| Its own description | smart marketing harness which can use and intrigrate with diffrent tools and ai models to compete a barnds end to end marketing setup and daily need and long term strategic plaing with physcological knowdelgege as its back and with multi industry information taking capabilities |
| Owns | marketing plans and trackers; campaign briefs; psychology citations |
| Refuses | publishing; spending ad money; building sites or ads itself |
| Kind | docs-only |

## 2. Where it sits

| Relation | Repo |
|---|---|
| Hub | `smartcore` (every part meets through it) |
| Lead | none |
| Under it | `samrtweb`, `smartads`, `smartseo` |
| Outside apps | only through `smartconnet` |

## 3. Proven (each with its proof)

Nothing in this repo is proven yet beyond its harness files.

## 4. Open work, in order

| Id | Work | Done when |
|---|---|---|
| MKT-01 | system design: levels L0-L6 per brand, psychology per step, hand-off to web, ads, seo by event | design check passes |
| MKT-02 | a brand starts at L0 when sales.deal.won.v1 arrives | consumer test |
| MKT-03 | the marketing plan per industry pack | plan cites marketing-psychology models |

## 5. Code and data

No code yet.

## 6. Events

| Direction | Events |
|---|---|
| Provides | `marketing.brief.ready.v1` |
| Consumes | `sales.deal.won.v1`, `register.brand.created.v1`, `seo.audit.done.v1` |
| Emitted by the code today | none |


## 7. Stories and checks

- **Stories:** MKT-00-harness (2 test cases).
- **Design package filled:** no, still the template.
- **Gate (`bash tests/ci.sh`):** the harness file check only.

## 8. What it takes over from the old build

Held until Vibhor asks for each by name (2 Jan 2027); nothing is moved, copied or switched off by an agent.

| Kind | Asset | Taken from (retiring, read only for the move) |
|---|---|---|
| command | `/marketing` | taken from `/data/nara/.agent/workflows/marketing.md` |
| pipeline | `marketing` | taken from `/data/nara/.agent/config/pipelines.json` |
| tool | `mediagini` | taken from `/data/nara/tools/mediagini` |
| tool | `shots` | taken from `/data/nara/tools/shots` |
| tool | `social-planner` | taken from `/data/nara/tools/social-planner` |
| workflow | `ab-test` | taken from `/data/nara/.agent/workflows/library/ab-test.py` |
| workflow | `brand-lane` | taken from `/data/nara/.agent/workflows/library/brand-lane.md` |

## 9. Skills and knowledge it uses

| Kind | Names |
|---|---|
| Skills (anythingharness `library/skills/`) | `marketing-plan`, `marketing-psychology`, `product-marketing`, `content-strategy`, `marketing-onboarding` |
| Knowledge | shared/sources/marketing_pipeline.py (L0-L6); shared/brands/*/marketing-tracker.md |

## 10. Rules it keeps

| Rule | Enforced by |
|---|---|
| Drafts only; nothing is sent, spent, published or taken live by an agent | the roles in `.kilo/agent/`; Vibhor presses Send, only from line 2830 |
| No price outside `prices.json` | shared/company/prices.json; price ids only |
| People and brands are smartregister ids; private values only in smartvault | ADR-019, ADR-020 |
| Reads nothing in /data, /data2 or /data3 | anythingharness `tools/root_only.py` |
| Overlap with another part goes to Vibhor | `ah overlap` |
| A person merges to main | pull requests only |

## 11. Branches and history

- **Branches:** `build/setup`, `harness/setup`, `main`, `origin/build/setup`, `origin/harness/setup`, `origin/main`.
- **Commits:** 10; last: a17837d 2027-01-02 feat(harness): old-build assets held until Vibhor asks for each by name.

## Notes

- The work list and its Activity Log: `.agent/telos.md`.
- Suite decisions: `/root/smartcore/suite/adr/`; suite plan: `/root/smartcore/suite/PLAN.md`.
