# Referencia de configuracio

## Regla de canvi

Configureu primer Odoo i despres valideu el mapa publicat amb la seva URL. El frontend assumeix que la configuracio rebuda es valida; valors invalids de tiles o schemas poden fallar en execucio.

Font: `../../community-maps-frontend/src/hooks/useTile/index.ts:9-29`, `../../community-maps-backend/community_maps/models/cm_form_model.py:32-45`.

## Mapa (`cm.map`)

| Configuracio | Efecte verificat |
|---|---|
| `slug_id` | Identifica el mapa en les rutes i les crides API. |
| `colorschema_id` | Proporciona colors que el frontend injecta com a variables CSS. |
| `tile_style` | Selecciona `osm`, `arcgisonlineLightGray`, `stadiaOutdoors` o `stadiaSmoothDark`; sense valor, frontend usa OSM. |
| `lat_default`, `lng_default` | Centre inicial del mapa. |
| `allow_filter_by_*` | Habilita filtres de grup, categoria, estat i crowdfunding. El frontend completa amb `true` els valors absents a `showFilters`. |
| `crowdfunding_type` | `none`, `invoicing_amount` o `submission_amount`; condiciona filtre i progres. |
| `show_progress_on_marker` | Afegeix progres al marcador quan hi ha crowdfunding. |
| Categories, formularis, presentadors i grups permesos | Limiten les opcions administratives i alimenten la configuracio publica. |
| Propostes | Defineix formulari generic, categories habilitades i textos/CTA del flux de proposta. |
| `privacy_link`, `cookies_link` | Enllacos legals exposats a la configuracio. |

Fonts: `../../community-maps-backend/community_maps/models/cm_map.py:12-100`, `../../community-maps-backend/community_maps/views/cm_map.xml:32-119`, `../../community-maps-frontend/src/providers/MapConfig/index.tsx:46-88`, `../../community-maps-frontend/src/lib/tiles.ts:7-56`.

**Pendent de validar.** La vista Odoo marca diversos camps obligatoris que el model Python no declara com a `required`; imports o RPC poden crear mapes incomplets. Font: `../../community-maps-backend/community_maps/models/cm_map.py:12-22` i `../../community-maps-backend/community_maps/views/cm_map.xml:34-38`.

## Llocs, categories i filtres

| Configuracio | Efecte verificat |
|---|---|
| Estat del lloc | Neix `draft`; nomes els `published` apareixen al llistat. |
| Categoria | Aporta slug, icona, colors i descripcio al marcador i als filtres. |
| Coordenades | Determinen la posicio; el frontend normalitza comes decimals. |
| Interaccio | El backend admet `none`, `form` o `external_link`. |
| Filtres personalitzats | Es configuren per grup i s'apliquen al client amb `mapFilters`. |
| Actiu/crowdfunding | Alimenten filtres i estil/progres del marcador. |

Fonts: `../../community-maps-backend/community_maps/models/cm_place.py:73-151`, `../../community-maps-backend/community_maps/models/cm_place_category.py:5-38`, `../../community-maps-backend/community_maps/models/cm_filter.py:5-46`, `../../community-maps-frontend/src/providers/Places/index.tsx:50-87`, `../../community-maps-frontend/src/hooks/useQueryFilters/index.ts:8-41`.

## Formularis JSON

Un formulari consumible necessita `json_initial_data`, `json_schema` i `json_uischema`. Pot mapar dades a camps de `crm.lead` com a text, numero, centims o moneda textual. El frontend el renderitza amb JSON Forms i AJV.

Fonts: `../../community-maps-backend/community_maps/models/cm_form_model.py:25-45`, `../../community-maps-backend/community_maps/models/cm_form_submission.py:106-133`, `../../community-maps-frontend/src/jsonforms/providers/Forms/index.tsx:56-154`.

**Pendent de validar.** No hi ha exemples de schemas reals al repositori. Abans de crear-ne un, exporteu un formulari funcional de l'Odoo de destinacio i valideu-lo al mapa en un entorn no productiu.

## Presentadors

El presentador defineix les dades que es mostren al detall. Odoo genera metadades a partir del JSON schema, pot aplicar valors per defecte i renderitza valors/labels com a plantilles Jinja. El detall retorna `schemaData`, `jsonSchema` i `uiSchema`.

Fonts: `../../community-maps-backend/community_maps/models/cm_place.py:299-407`, `../../community-maps-backend/community_maps/models/cm_place.py:456-522`.

**Atencio.** HTML, Markdown i Jinja impliquen una superficie de seguretat. No concediu edicio d'aquests camps sense revisar `divergencies-i-validacions.md`.

## Controls que es poden alterar per URL

| Parametre | Efecte verificat |
|---|---|
| `mapPlace` | Selecciona un lloc. |
| `hideInfoPlace` | Oculta la informacio del lloc. |
| `mapFilters` | Serialitza filtres de categoria, estat i personalitzats. |
| `hiddenFilters`, `hideCategoryFilter` | Oculten controls de filtre. |
| `fitBoundsCentering` | Forca centrar segons tots els llocs. |
| `suggestplace`, `filter`, `searcher` | Activen o desactiven controls. |

Font: `../../community-maps-frontend/src/providers/Query/index.tsx:76-88`, `../../community-maps-frontend/src/components/Map/Controls.tsx:14-35`.
