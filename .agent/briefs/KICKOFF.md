# Kickoff: smartmarketing chat (with smartweb, smartads, smartseo)

Read `AGENTS.md` in each of the four folders of this workspace, plan sections 2c, 3 and 15 in `/root/smartsite/.kilo/plans/1798799470183-sales-addon-module-template-plan.md`. Load skills `system-design-kit`, `marketing-plan`, `marketing-psychology`, `explainer-docs`.

Work, in order, lead repo first:

1. **smartmarketing `.agent/SYSTEM-DESIGN.md`** with Search first: fold in `/root/anythingharness/shared/sources/marketing_pipeline.py (copied from /data/nara/.agent/scripts, 1 Jan 2027)` (levels L0-L6 and their dependencies) and the brand `marketing-tracker.md` files. It starts when smartcore emits `sales.deal.won.v1`, sets the client at L0, and hands work to smartweb, smartads and smartseo by event. Stories and masters for levels, campaign and hand-off.
2. **One system design each** for smartweb (lanes: WordPress, custom, Payload, Astro; from `tools/open-design`, `hosting engine`, the WordPress skills), smartads (Meta, Google, YouTube; from the ads skills and MediaGini), smartseo (from `tools/seo-engine` at 962deb5).
3. Every design passes anythingharness: `cd /root/anythingharness && ./ah check smartsite:masters --dir <repo>/.agent/masters` and the design check.
4. **Run `ah overlap`** with the four descriptions; any overlap goes to Vibhor as an MCQ, never settled by an agent.
5. Show Vibhor the four designs; no code before his yes in each repo's `.agent/design-approvals.jsonl`.

Rules: drafts only; nothing is published, sent or spent by an agent; no price outside `prices.json`.
