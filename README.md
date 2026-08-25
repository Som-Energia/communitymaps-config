# Configuració i coneixement de Community Maps

Aquest repositori reuneix els artefactes operatius que complementen Community Maps: configuracions versionades, scripts d'importació, coneixement verificat del sistema i la skill per consultar-lo amb evidència.

No conté l'aplicació web, l'addon Odoo ni la infraestructura de desplegament. Per treballar amb el sistema complet, prepareu el workspace amb els repositoris germans.

## Preparació ràpida

1. Creeu un directori contenidor per als repositoris de Community Maps.
2. Cloneu aquest repositori, el frontend, el backend i la wiki com a directoris germans.
3. Comproveu que cada repositori té el seu propi estat Git.

```bash
mkdir MapaSomComunitats
cd MapaSomComunitats

git clone git@github.com:Som-Energia/communitymaps-config.git
git clone git@gitlab.com:community-maps/community-maps-frontend.git
git clone --branch 12.0 git@gitlab.com:community-maps/community-maps-backend.git
git clone git@git.coopdevs.org:coopdevs/comunitats-energetiques/documentacio.wiki.git

git -C communitymaps-config status --short --branch
git -C community-maps-frontend status --short --branch
git -C community-maps-backend status --short --branch
git -C documentacio.wiki status --short --branch
```

El resultat esperat és aquest:

```text
MapaSomComunitats/
├── communitymaps-config/
├── community-maps-frontend/
├── community-maps-backend/
└── documentacio.wiki/
```

Cal tenir accés als remots de GitHub, GitLab i git.coopdevs.org. Si només voleu consultar configuracions i coneixement, no cal arrencar cap aplicació.

## Què hi ha aquí

| Directori | Contingut | Ús |
|---|---|---|
| `eie/` | JSON Schema, UI Schema i mapatges de camps per a EiE. | Configurar formularis i presentadors. |
| `scripts/` | Scripts d'importació i fitxers de mostra per a Odoo. | Importar o preparar dades de llocs. |
| `knowledge/` | Arquitectura, configuració, API, operació i divergències verificades. | Entendre i operar Community Maps amb fonts. |
| `skills/` | Skill `community-maps-knowledge`. | Guiar agents perquè consultin el coneixement i citin l'evidència. |

## Consultar el coneixement

Comenceu per [`knowledge/README.md`](knowledge/README.md). Aquest document indica quina font cal llegir segons el tema i diferencia entre comportament verificat, documentat, deduït o pendent de validar.

Abans d'aplicar canvis de configuració, reviseu [`knowledge/divergencies-i-validacions.md`](knowledge/divergencies-i-validacions.md). Conté riscos coneguts de permisos, formularis, CORS, iframe i dades entre mapes que requereixen validació en una instància controlada.

## Habilitar la skill al workspace

La definició canònica és [`skills/community-maps-knowledge/SKILL.md`](skills/community-maps-knowledge/SKILL.md). Des de l'arrel del workspace, configureu el vostre agent perquè la carregui abans de respondre consultes de Community Maps.

Per a eines que només detecten skills a `skills/` a l'arrel del workspace, creeu un fitxer pont que apunti a la definició canònica:

```text
MapaSomComunitats/
└── skills/
    └── community-maps-knowledge/
        └── SKILL.md
```

El fitxer pont ha d'indicar que s'ha de carregar `communitymaps-config/skills/community-maps-knowledge/SKILL.md`. No copieu la definició completa: el repositori `communitymaps-config` és l'única font canònica.

## Límits d'aquest repositori

- No conté secrets, fitxers `.env`, base de dades Odoo ni inventari d'infraestructura.
- No demostra que els schemas d'exemple siguin els que hi ha desplegats en producció.
- No substitueix els repositoris de frontend i backend per compilar, provar o desplegar l'aplicació.

Per validar un canvi que afecti una comunitat, useu una instància no productiva i seguiu la verificació mínima descrita a [`knowledge/operacio.md`](knowledge/operacio.md).
