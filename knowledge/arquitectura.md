# Arquitectura i fluxos

## Visio general

**Verificat.** Community Maps te un frontend Next.js que mostra mapes Leaflet i un addon Odoo que administra la configuracio, els llocs i les submissions. El navegador parla amb un BFF Next.js; aquest reenvia les peticions a Odoo amb una API key que queda al servidor.

Fonts: `../../community-maps-frontend/src/hooks/useMakeRequest/index.ts:11-64`, `../../community-maps-frontend/src/hooks/useBackendRequest.ts:12-52`, `../../community-maps-backend/community_maps/controllers/cm_map_controller.py:5-21`.

```text
Persona -> URL del mapa -> Frontend Next.js / BFF -> API REST Odoo -> models Odoo / CRM
                    ^             |
                    |             +-> tiles, Nominatim i iframe opcional
                    +-> configuracio, llocs, detall i formularis
```

## Unitats de domini

| Element | Responsabilitat | Evidencia |
|---|---|---|
| Comunitat | Identificador de frontend que resol host i token per variables d'entorn. | `../../community-maps-frontend/src/lib/env.ts:1-15` |
| Mapa (`cm.map`) | Tema, tiles, centre, filtres, formularis, categories, propostes i crowdfunding. | `../../community-maps-backend/community_maps/models/cm_map.py:12-100` |
| Lloc (`crm.team`, tipus `map_place`) | Punt geografic publicable, categoria, presentador, interaccio i objectiu. | `../../community-maps-backend/community_maps/models/cm_place.py:71-151` |
| Proposta (`map_place_proposal`) | Lloc encara no publicat creat des del flux de proposta. | `../../community-maps-backend/community_maps/models/cm_map.py:200-267` |
| Submission (`crm.lead`) | Registre CRM d'un formulari enviat, amb metadades flexibles. | `../../community-maps-backend/community_maps/models/cm_form_submission.py:8-25` |
| Formulari | JSON Schema, UI Schema i mapatge cap a camps CRM. | `../../community-maps-backend/community_maps/models/cm_form_model.py:5-45` |
| Presentador | Schema i metadades per mostrar el detall del lloc. | `../../community-maps-backend/community_maps/models/cm_presenter_model.py:4-15` |

## Fluxos principals

### Visualitzar i filtrar

1. La pagina `/{lng}/{community}/maps/{slug}` carrega configuracio i llocs.
2. El BFF resol `{COMMUNITY}_HOST` i `{COMMUNITY}_SECRET_TOKEN`, i envia `API-KEY` a Odoo.
3. El client renderitza tiles, marcadors clusteritzats, cerca i filtres sobre el cataleg ja carregat.
4. En clicar un lloc, demana el seu detall i obre el popup.

Fonts: `../../community-maps-frontend/src/app/[lng]/[community]/maps/[slug]/page.tsx:10-24`, `../../community-maps-frontend/src/providers/Places/index.tsx:50-115`, `../../community-maps-frontend/src/providers/Places/lib.ts:71-126`, `../../community-maps-frontend/src/components/Map/Places.tsx:62-215`.

### Registrar interes en un lloc

1. El detall retorna schema, UI schema i dades del formulari/presentador.
2. JSON Forms valida amb AJV i envia `type`, `slug`, `mapSlug`, `mapUrl` i `data`.
3. Odoo crea un `crm.lead` de tipus `place_submission`, desa metadades i actualitza el progres si escau.

Fonts: `../../community-maps-frontend/src/jsonforms/providers/Forms/index.tsx:56-154`, `../../community-maps-backend/community_maps/services/cm_map_service.py:43-88`, `../../community-maps-backend/community_maps/models/cm_place.py:539-582`.

### Proposar un lloc

1. La persona tria categoria, situa l'adreca i completa el formulari.
2. El frontend envia `type: "suggestPlace"` amb el slug del formulari i el mapa.
3. Odoo crea un `map_place_proposal` i una submission CRM; un administrador l'ha de convertir a `map_place` i publicar-la perque aparegui al mapa.

Fonts: `../../community-maps-frontend/src/components/SuggestPlaceControl/PopupContent.tsx:19-76`, `../../community-maps-frontend/src/components/SuggestPlaceControl/Steps/FormStep.tsx:51-145`, `../../community-maps-backend/community_maps/services/cm_map_service.py:52-64`, `../../community-maps-backend/community_maps/models/cm_place.py:524-536`.

## Integracions externes

| Integracio | Us | Estat |
|---|---|---|
| Odoo REST (`base_rest`) | Configuracio, llocs, detall i formularis. | **Verificat** |
| Leaflet | Renderitzat de mapa i capes. | **Verificat** |
| Nominatim | Cerca geografica a partir de tres caracters; pot limitar paisos. | **Verificat**: `../../community-maps-frontend/src/components/SearchControl/Input.tsx:78-88`, `../../community-maps-frontend/src/hooks/useGeocoder/index.ts:12-39` |
| Iframe / `postMessage` | Integrar el mapa en un web host i propagar `mapUrl`/`mapPlace`. | **Verificat**: `../../community-maps-frontend/src/providers/Iframe/index.tsx:26-85` |

Vegeu `divergencies-i-validacions.md` per riscos d'autoritzacio, CORS i iframe.
