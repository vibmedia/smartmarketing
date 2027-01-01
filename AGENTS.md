# AGENTS.md: smartmarketing

The marketing lead repo of SmartSite.

## At a glance

- **Its job:** the marketing lead: runs a brand's marketing levels L0 to L6, the campaign psychology, and hands work to smartweb, smartads and smartseo.
- **Its own description (GitHub):** "smart marketing harness which can use and integrate with different tools and AI models to complete a brand's end to end marketing setup and daily need and long term strategic planning with psychological knowledge as its back and with multi industry information taking capabilities".
- **Where it stands:** setup only. Its design comes first (system design, stories, masters), then Vibhor's yes, then the build (D-459, D-242).
- **How it is checked:** the harness is `vibmedia/anythingharness`, pinned in `.agent/harness.lock`. Harness files live in `.agent/`.
- **When it runs:** starts when smartcore emits `sales.deal.won.v1` for a new client; smartcore decides when each part is used in a campaign, funnel or pipeline.

```mermaid
flowchart LR
  C["smartcore decides when"] --> M["smartmarketing"]
  M --> W["smartweb"]
  M --> A["smartads"]
  M --> S["smartseo"]
  AH["anythingharness"] -. checks .-> M & W & A & S
```

## Start here (a new Kilo chat in this repo)

| Step | Do |
|---|---|
| 1 | Read this file and `.agent/PROGRESS.md` |
| 2 | Read plan sections 2c, 3 and 15 in `/root/smartsite/.kilo/plans/1798799470183-sales-addon-module-template-plan.md` |
| 3 | First job: `.agent/SYSTEM-DESIGN.md` with its Search first section (skill `system-design-kit`), folding in the older systems below |
| 4 | Then stories in `.agent/stories/` and masters in `.agent/masters/`, checked by `ah check smartsite:masters --dir .agent/masters` in `/root/anythingharness` |
| 5 | Then Vibhor's yes in `.agent/design-approvals.jsonl`; only then code |

## Older systems to fold in

- `scripts/marketing_pipeline.py` and brand `marketing-tracker.md` files (L0-L6 levels, 126 brands)
- the marketing skills in anythingharness's library (marketing-plan, marketing-psychology, product-marketing, content-strategy)

## Rules

| Rule | Source |
|---|---|
| Drafts only: nothing is published, sent or spent by an agent; Vibhor publishes and spends | AGENTS.md of `/root/smartsite`; D-547 |
| No price that is not in `prices.json` | `/data/nara/smartsite-all/repo/company/prices.json` |
| Client words pass copy_guard and the no-slop gate | `/data/nara/.agent/skills/client-copy-guard/scripts/copy_guard.py`, `no_slop_gate.py` |
| People and brands are smartregister ids; private values only in smartvault | ADR-019 in `/root/smartsite/adr/` |
| Overlap with another part is told to Vibhor, never settled by an agent | plan section 15; `ah overlap` |
| No agent merges to main | a person merges the pull request |

## Layout

| Path | Holds |
|---|---|
| `.agent/` | SYSTEM-DESIGN.md, stories, masters, PROGRESS.md, GATES.md, criteria.json, evidence, harness.lock |
| `.kilo/agent/` | builder, checker, critic, maintainer |
| Sub-repos | `/root/samrtweb`, `/root/smartads`, `/root/smartseo` (their own harness each; smartmarketing calls them, they never call each other) |

## Notes

- Repo: `https://github.com/vibmedia/smartmarketing`. Its name is used as it is.
