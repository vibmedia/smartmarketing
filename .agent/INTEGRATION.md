# smartmarketing: how it joins the SmartSite system

Written by anythingharness (`ah integrate`, AH-10). Parts meet only through smartcore's event bus (CloudEvents outbox); no part reads another's schema. This list is a draft contract: confirm it in `.agent/SYSTEM-DESIGN.md`, then Vibhor's yes.

| Direction | Event |
|---|---|
| provides | `marketing.brief.ready.v1` |
| consumes | `sales.deal.won.v1` |
| consumes | `register.brand.created.v1` |
| consumes | `seo.audit.done.v1` |

```mermaid
flowchart LR
  smartmarketing -->|"marketing.brief.ready.v1"| samrtweb
  smartmarketing -->|"marketing.brief.ready.v1"| smartads
  smartmarketing -->|"marketing.brief.ready.v1"| smartseo
  smartregister -->|"register.brand.created.v1"| smartmarketing
  smartsales -->|"sales.deal.won.v1"| smartmarketing
  smartseo -->|"seo.audit.done.v1"| smartmarketing
```

Full map of all 15 parts: `ah integrate suites/smartsite/harnesses.json --map` in anythingharness.
