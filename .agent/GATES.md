# smartmarketing gates

| Rule | Enforced by |
|---|---|
| Nothing published, sent or spent by an agent | .kilo/agent deny rules; builder.md |
| Masters follow the harness format | `ah check smartsite:masters --dir .agent/masters` (anythingharness) |
| No secret in the repo | gitleaks before every commit |
| No agent merges to main | a person merges the pull request |
| Refuses: publishing | critic.md review + checker diff review |
| Refuses: spending ad money | critic.md review + checker diff review |
| Refuses: building sites or ads itself | critic.md review + checker diff review |
| Design before build: Search first, stories with EARS and TCs, masters | anythingharness `ah suite` (design_has_search_first, stories_have_ears_and_tcs, masters_folder) |
| Boundary, limits and ledger in place | anythingharness `ah suite` (boundary_declared, limits_are_numbers, ledger_rows_have_undo) |
| Every old-build asset this part takes over is listed, and moves only by its own story with an undo | anythingharness `ah takeover` (.agent/TAKEOVER.md) |

## Stop conditions

- Same step fails twice: stop and report (D-488).
- Spend cap 0.
