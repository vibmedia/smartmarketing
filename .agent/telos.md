# Telos: smartmarketing

The work of this repo, read first by every chat in it and posted to by every seat that works on it. Format from
`shared/brands/_template/telos.md` (danielmiessler/Telos). Facts are collected by script; the Activity Log is append only.

## At a glance

- **Mission:** Run a brand's marketing from level L0 to L6 with psychology behind each step, and hand the work to smartweb, smartads and smartseo.
- **Department:** Vani (CMO).
- **State (2027-01-02):** setup only: harness, no product code yet.
- **Next:** MKT-01: system design: levels L0-L6 per brand, psychology per step, hand-off to web, ads, seo by event.
- **Full picture:** `END-TO-END.md` at the repo root.

```mermaid
flowchart LR
  P["proven: 0"] --> N["next: MKT-01"] --> O["open: 3"]
```

## Entity overview

- **Name:** smartmarketing (`github.com/vibmedia/smartmarketing`)
- **Its own description:** smart marketing harness which can use and intrigrate with diffrent tools and ai models to compete a barnds end to end marketing setup and daily need and long term strategic plaing with physcological knowdelgege as its back and with multi industry information taking capabilities
- **Kind:** docs-only
- **Stage:** setup only: harness, no product code yet

## Mission

Run a brand's marketing from level L0 to L6 with psychology behind each step, and hand the work to smartweb, smartads and smartseo.

## Goals (G1 is highest; each next goal is half as important)

- G1: system design: levels L0-L6 per brand, psychology per step, hand-off to web, ads, seo by event (MKT-01). Done when: design check passes.
- G2: a brand starts at L0 when sales.deal.won.v1 arrives (MKT-02). Done when: consumer test.
- G3: the marketing plan per industry pack (MKT-03). Done when: plan cites marketing-psychology models.

## KPIs

| ID | Metric | Target | Current |
|---|---|---|---|
| K1 | open work items done | 0 of 3 | 0 |
| K2 | proven parts with a planted break seen failing | 0 | 0 |
| K3 | gate parts passing | all | no gate yet |

## Strategies

- S1: one story per worktree, tests written first from the story's test cases; a fresh checker writes the evidence.
- S2: the build order is system design, stories, masters and screens, Vibhor's yes, build, verify, deploy (D-459).
- S3: reach other parts only through smartcore's API and events.

## Risk register

| Risk | Impact | Mitigation |
|---|---|---|
| building before the design is approved | High | design check in the gate; no code without a row in `.agent/design-approvals.jsonl` |
| a client-facing word with doubt or an AI tell | High | copy_guard and the no-slop gate before anything is shown |
| two parts doing the same job | Medium | `ah overlap`; Vibhor decides |

## Tech stack

- **Stack:** docs and scripts, checked by anythingharness
- **Harness:** vibmedia/anythingharness, pinned in `.agent/harness.lock`

## Team

| Name | Role | Focus |
|---|---|---|
| Vibhor | owner, approves designs, spend and go-live | the gates |
| builder, checker, critic, maintainer | the four roles in `.kilo/agent/` | one story at a time |

## Active projects

| Id | Work | Priority | Status | Done when |
|---|---|---|---|---|
| MKT-01 | system design: levels L0-L6 per brand, psychology per step, hand-off to web, ads, seo by event | Critical | Next | design check passes |
| MKT-02 | a brand starts at L0 when sales.deal.won.v1 arrives | High | Waiting | consumer test |
| MKT-03 | the marketing plan per industry pack | Planned | Waiting | plan cites marketing-psychology models |

## Notes

- The full picture of this repo: `END-TO-END.md`. Suite decisions: `/root/smartcore/suite/adr/`.
- Seats that work here post one line below, newest first; a post replaces nothing above it.

## Current state: activity log

> Newest at the top; these override anything above. One post per piece of work. No phone number, price or message text.

### 2027-01-02: Atom (SmartSite Kilo chat): decided
- Work distributed to this repo by Vibhor's order (2 Jan 2027: "distribute the work in their repos via telos"). Proven so far: nothing built yet. Next: MKT-01, system design: levels L0-L6 per brand, psychology per step, hand-off to web, ads, seo by event.
- Evidence: `END-TO-END.md` in this repo; facts collected from git, the gate and the stories on 2027-01-02.
