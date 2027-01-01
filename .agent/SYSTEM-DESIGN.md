# smartmarketing: system design

(one line: what this repo is for)

Build order (D-459): system design, stories, master files and screens, Vibhor's yes in `.agent/design-approvals.jsonl`, build, verify, deploy.

## At a glance

- **Job:** the marketing lead: runs a brand's marketing levels L0 to L6 and the campaign psychology, and hands work to samrtweb, smartads and smartseo
- **Bar to match (best in market):** google/meridian (Apache-2.0): media mix model, budget effect per channel; growthbook/growthbook (MIT core): every plan carries an experiment with a measured result
- **Boundary:** `catalog-info.yaml` (what it owns, what it refuses).
- **Limits:** `.agent/limits.json`, read by code, never by a person's memory.

## 1. Search first (D-217)

| Need | Adopted | Hand-rolled, and why |
|---|---|---|
| match: google/meridian (Apache-2.0): media mix model, budget effect per channel | candidate, decided in this design | |
| match: growthbook/growthbook (MIT core): every plan carries an experiment with a measured result | candidate, decided in this design | |

## 2. Parts

| Part | Path | Does |
|---|---|---|

## 3. Data flow

```mermaid
flowchart LR
  C["smartcore"] -->|events| P["smartmarketing"]
  P -->|events| C
```

## 4. How this follows SmartSite's system design

| Rule | Here |
|---|---|
| One code, assembled per industry | |
| Tenants walled by the database (row-level security) | |
| Rows never deleted | |
| Drafts only; a person sends, spends and publishes | |
| Human layer: a screen a person can use without a terminal | |
