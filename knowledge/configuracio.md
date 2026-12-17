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
| `lat_default`, `lng_default`, `zoom_default` | Centre i zoom usats en mode `static`, si no hi ha una sobreescriptura per URL. Vegeu [centre i zoom a l'iframe](#centre-i-zoom-a-liframe). |
| `centering_mode` | `static` usa els valors fixos; `fit-bounds` calcula centre i zoom per enquadrar els llocs. |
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
| `fitBoundsCentering` | Amb un valor no buit, forca calcular centre i zoom segons els llocs, encara que el backend estigui en mode `static`. Vegeu [centre i zoom a l'iframe](#centre-i-zoom-a-liframe). |
| `suggestplace`, `filter`, `searcher` | Activen o desactiven controls. |

Font: `../../community-maps-frontend/src/providers/Query/index.tsx:76-88`, `../../community-maps-frontend/src/components/Map/Controls.tsx:14-35`.

## Centre i zoom a l'iframe

**Verificat al codi local el 2026-12-17.** Es pot tenir **centre i zoom fixos per defecte al backend i activar l'enquadrament dinamic per URL** amb `fitBoundsCentering=1`. No cal modificar codi.

### Configuracio rapida

1. A la configuracio del mapa a Odoo (`cm.map`), establiu `centering_mode = static` (opcio «Use always default values»).
2. Definiu `lat_default`, `lng_default` i `zoom_default` amb el centre i zoom desitjats.
3. Useu la URL del mapa sense `fitBoundsCentering` per conservar aquests valors, o afegiu-hi `fitBoundsCentering=1` per calcular l'enquadrament segons els llocs.

Exemples il·lustratius del `src` de l'iframe; substituiu la base per la URL real del mapa:

```text
Centre i zoom fixos:  https://mapa.example/URL_DEL_MAPA
Enquadrament dinamic: https://mapa.example/URL_DEL_MAPA?fitBoundsCentering=1
Amb altres params:   https://mapa.example/URL_DEL_MAPA?filter=false&fitBoundsCentering=1
```

### Prioritat i limits

Sense `mapPlace`, la decisio es aquesta:

| `centering_mode` al backend | `fitBoundsCentering` a la URL | Resultat |
|---|---|---|
| `static` | Absent o buit | Centre i zoom configurats al backend. |
| `static` | `1` | Centre i zoom calculats segons els llocs. |
| `fit-bounds` | Absent o buit | Centre i zoom calculats segons els llocs. |
| Qualsevol | Qualsevol valor no buit, inclosos `0` i `false` | Activa l'enquadrament dinamic. |

- **Per tornar als valors fixos**, manteniu `static` al backend i elimineu `fitBoundsCentering` de la URL. `fitBoundsCentering=0` i `fitBoundsCentering=false` NO el desactiven: el frontend comprova si la cadena es no buida, no si representa un boolea cert.
- **`mapPlace` te prioritat**: quan s'indica, s'entra a la branca de seleccio i enquadrament del lloc, en comptes de la decisio anterior.
- **No es poden enviar coordenades o un zoom arbitraris per URL** amb el parser actual. Aixo no impedeix alternar entre els valors fixos del backend i el calcul dinamic. Davant la pregunta «es pot fixar centre i zoom a l'iframe?», expliqueu aquesta combinacio; respondre nomes «no hi ha parametres de latitud, longitud o zoom» es incomplet.
- «Fix» vol dir que s'usen els valors configurats per centrar el mapa; no bloqueja la navegacio de la persona usuaria.

Fonts:

- Camps i opcions de backend: `../../community-maps-backend/community_maps/models/cm_map.py:179-183`; camps a la vista Odoo: `../../community-maps-backend/community_maps/views/cm_map.xml:62-65`.
- Configuracio publica (`latDefault`, `lngDefault`, `zoomDefault`, `centeringMode`): `../../community-maps-backend/community_maps/models/cm_map.py:332-338`.
- Parametres acceptats i lectura de `fitBoundsCentering` com a cadena: `../../community-maps-frontend/src/providers/Query/index.tsx:76-88`.
- Prioritat de `mapPlace`, condicio OR del calcul dinamic i aplicacio dels valors fixos: `../../community-maps-frontend/src/components/Map/Places.tsx:116-155`.

### Validacio en una instancia

Amb un mapa que tingui llocs i sense `mapPlace`, compareu les dues URLs: sense el parametre ha d'usar el centre i zoom de backend; amb `fitBoundsCentering=1` ha d'enquadrar els llocs. Retireu el parametre i recarregueu per comprovar el retorn als valors fixos. Aquesta comprovacio en una instancia desplegada es independent de la verificacio del codi local anterior.
