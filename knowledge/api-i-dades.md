# API i dades

## Contracte efectivament consumit

El navegador usa el BFF intern. El BFF reenvia a Odoo amb la ruta base configurada per comunitat.

| BFF frontend | Upstream Odoo | Metode | Us |
|---|---|---|---|
| `/api/{community}/maps/{map}/config` | `/maps/{map}/config` | GET | Configuracio publica del mapa. |
| `/api/{community}/maps/{map}/places` | `/maps/{map}/places` | GET | Cataleg de llocs publicats. |
| `/api/{community}/maps/{map}/places/{id}` | ruta homologa | GET | Detall del lloc. |
| `/api/{community}/maps/forms` | `/maps/forms` | POST | Submission de lloc o proposta. |

Fonts: `../../community-maps-frontend/src/app/api/[community]/maps/[map_slug]/config/route.ts:10-22`, `../../community-maps-frontend/src/app/api/[community]/maps/[map_slug]/places/route.ts:10-27`, `../../community-maps-frontend/src/app/api/[community]/maps/[map_slug]/places/[id]/route.ts:13-60`, `../../community-maps-frontend/src/app/api/[community]/maps/forms/route.ts:12-55`.

**Pendent de validar.** El routing extern exacte sota `base_rest` no es pot deduir completament de l'addon; les rutes `places` i `forms` si estan declarades en el controlador. Font: `../../community-maps-backend/community_maps/controllers/cm_map_controller.py:5-21`.

## Autenticacio i entorn

Cada comunitat necessita dues variables server-side: `{COMMUNITY}_HOST` i `{COMMUNITY}_SECRET_TOKEN`. El BFF les resol i envia el token com a capcalera `API-KEY`; el token no s'exposa al client en el flux normal.

Fonts: `../../community-maps-frontend/src/lib/env.ts:1-15`, `../../community-maps-frontend/src/hooks/useBackendRequest.ts:21-45`.

No documenteu valors reals de secrets en aquest directori.

## Cossos de formulari

El frontend envia una estructura equivalent a:

```json
{
  "type": "place | placeDetails | suggestPlace",
  "slug": "slug-del-formulari",
  "mapSlug": "slug-del-mapa",
  "mapUrl": "url-publica-o-contenidora",
  "data": { "legalTermsAccepted": true },
  "child_place": "slug-opcional"
}
```

Font: `../../community-maps-frontend/src/jsonforms/providers/Forms/index.tsx:101-154`.

Per `place`, Odoo crea una submission. Per `suggestPlace`, crea una proposta i la seva submission; pot crear una submission addicional si el formulari ho configura.

Fonts: `../../community-maps-backend/community_maps/services/cm_map_service.py:43-69`, `../../community-maps-backend/community_maps/services/cm_map_service.py:71-122`.

## Respostes rellevants

| Resposta | Camps o comportament verificat |
|---|---|
| Config | `theme`, `crowdfunding`, `showFilters`, `legal`, formularis, categories, grups de filtre, propostes, coordenades i opcions de marcador. |
| Llista de llocs | Slug, mapa, categoria, filtres, coordenades, adreca, estat, progres, formulari o URL externa. |
| Detall de lloc | Afegeix `schemaData`, `jsonSchema` i `uiSchema` per al presentador. |

Fonts: `../../community-maps-backend/community_maps/models/cm_map.py:78-100`, `../../community-maps-backend/community_maps/models/cm_place.py:410-446`, `../../community-maps-backend/community_maps/models/cm_place.py:515-522`.

El BFF saneja els camps de detall amb format `markdown` abans de retornar-los. Font: `../../community-maps-frontend/src/app/api/[community]/maps/[map_slug]/places/[id]/route.ts:40-45`.
