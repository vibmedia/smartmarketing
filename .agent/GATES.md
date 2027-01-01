# smartmarketing gates

| Rule | Enforced by |
|---|---|
| Nothing published, sent or spent by an agent | .kilo/agent deny rules; builder.md |
| Masters follow the harness format | `ah check smartsite:masters --dir .agent/masters` (anythingharness) |
| No secret in the repo | gitleaks before every commit |
| No agent merges to main | a person merges the pull request |

## Stop conditions

- Same step fails twice: stop and report (D-488).
- Spend cap 0.
