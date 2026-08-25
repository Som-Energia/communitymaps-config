---
name: community-maps-knowledge
description: "Trigger: Community Maps, mapa configurable, cm.map, place, proposal, map config. Respon consultes amb evidencia, fonts i incerteses."
license: Apache-2.0
metadata:
  author: gentleman-programming
  version: "1.0"
---

# Community Maps Knowledge

## Activation Contract

Use this skill for questions about configuring, operating, extending, securing or diagnosing Community Maps.

## Hard Rules

- From the `communitymaps-config` repository root, read `knowledge/README.md` and the relevant `knowledge/*.md` files before answering.
- Prefer executable code over wiki documentation; label statements as **Verificat**, **Documentat**, **Deduccio** or **Pendent de validar**.
- Cite every operational claim with file paths relative to the knowledge document and lines.
- Read the cited source when the answer could change behavior, data, security, deployment or permissions.
- Do not expose secrets or invent environment values, JSON schemas, permissions or deployment steps.
- Surface contradictions from `knowledge/divergencies-i-validacions.md` before recommending a related change.

## Decision Gates

| Question | Read first |
|---|---|
| UI, controls, iframe, i18n | `knowledge/arquitectura.md`, `knowledge/configuracio.md` |
| Odoo configuration or submissions | `knowledge/configuracio.md`, `knowledge/api-i-dades.md` |
| API, BFF, data contracts | `knowledge/api-i-dades.md` |
| Production, permissions or security | `knowledge/operacio.md`, `knowledge/divergencies-i-validacions.md` |

## Execution Steps

1. Identify the affected domain and read its knowledge reference plus the divergences register.
2. Open the cited source before asserting behavior or recommending a production change.
3. Reconcile code and wiki evidence; report any mismatch rather than selecting one silently.
4. Give the answer with its source paths, confidence label and validation action when needed.

## Output Contract

Return the direct answer, followed by `Fonts:` and `Confiança:`. If evidence conflicts or is absent, state the uncertainty and the exact validation needed.

## References

- `knowledge/README.md`
- `knowledge/divergencies-i-validacions.md`
