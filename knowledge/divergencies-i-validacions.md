# Divergencies, riscos i validacions pendents

No useu aquesta llista per afirmar que un comportament es desitjat. Son observacions del codi o contradiccions documentals que requereixen prova en una instancia controlada.

| Prioritat | Tema | Evidencia i impacte | Accio de validacio |
|---|---|---|---|
| Alta | Detall fora del mapa | La cerca de detall no filtra `place` per `map_id`; amb un slug conegut podria retornar un lloc d'un altre mapa. `../../community-maps-backend/community_maps/services/cm_map_service.py:124-142` | Crear dos mapes i provar un slug creuat amb una API key valida. |
| Alta | Categories de proposta | El backend no comprova que la categoria enviada estigui autoritzada per al mapa o per a propostes. `../../community-maps-backend/community_maps/services/cm_map_service.py:90-122` | Enviar una categoria externa per API en entorn de prova. |
| Alta | Consentiment legal | El BFF no rebutja explicitament `legalTermsAccepted: false`; la UI si el requereix. `../../community-maps-frontend/src/app/api/[community]/maps/forms/route.ts:12-40`, `../../community-maps-frontend/src/components/LegalCheck/index.tsx:75-95` | Fer POST directe amb `false` i confirmar la validacio d'Odoo. |
| Alta | Permisos Odoo | L'ACL local dona CRUD sense grup a models propis i a `crm.team`; els permisos efectius depenen d'altres addons. `../../community-maps-backend/community_maps/security/ir.model.access.csv:1-13` | Auditar usuaris, grups i record rules a la BD desplegada. |
| Alta | HTML/Jinja | Presentadors poden processar plantilles Jinja i el sistema usa HTML/Markdown. `../../community-maps-backend/community_maps/models/cm_place.py:456-522` | Revisar qui pot editar schemas i provar escapament/XSS. |
| Mitjana | Filtres serialitzats | El backend retorna `filters_data` nomes per al primer filtre per un `return` dins del bucle. `../../community-maps-backend/community_maps/models/cm_place.py:269-284` | Crear un lloc amb dos filtres i comparar resposta/API/UI. |
| Mitjana | Cookies | `cookiesLink` comprova `privacy_link` dues vegades, de manera que pot ometre's si nomes hi ha cookies. `../../community-maps-backend/community_maps/models/cm_map.py:139-148` | Configurar nomes cookies i inspeccionar `config`. |
| Mitjana | Propostes inconsistents | `hasProposal` usa categories de proposta, pero `suggestPlaceForms` recorre categories generals. `../../community-maps-backend/community_maps/models/cm_map.py:118-127`, `../../community-maps-backend/community_maps/models/cm_map.py:164-197` | Configurar conjunts diferents i provar el control de proposta. |
| Mitjana | Notificacions crowdfunding | Si ja existeix la notificacio del primer llindar assolit, el codi deixa de revisar llindars inferiors. `../../community-maps-backend/community_maps/models/cm_place.py:584-605` | Simular progres que travessa diversos llindars. |
| Mitjana | Iframe | `postMessage` usa `*` i no valida `event.origin`. `../../community-maps-frontend/src/providers/Iframe/index.tsx:39-57`, `../../community-maps-frontend/public/iframe-integration.js:19-43` | Fixar dominis permesos abans d'usar-lo en contextos sensibles. |
| Mitjana | CORS | Next.js respon `Access-Control-Allow-Origin: *` fins i tot per metodes mutables. `../../community-maps-frontend/next.config.js:8-28` | Confirmar si es necessari i limitar origens/metodes. |
| Baixa | Idioma neerlandes belga | Configuracio usa `nl-be`, pero el directori es `nl-BE`; pot fallar en filesystems sensibles. `../../community-maps-frontend/src/lib/i18n.ts:13-15`, `../../community-maps-frontend/public/locales/nl-BE/translation.json` | Obrir una URL `nl-be` en Linux. |

## Divergencies documentals

| Tema | Estat |
|---|---|
| API | `community-maps-frontend/doc/data-model.md` descriu rutes i un model que no coincideixen amb el BFF i codi actual. Tracteu-lo com a historic fins que es reescrigui. |
| Secrets | La wiki usa diversos patrons de noms; el codi actual es la font canonica per al frontend: `{COMMUNITY}_HOST` i `{COMMUNITY}_SECRET_TOKEN`. |
| Crowdfunding | La documentacio antiga enumera tipus que el backend actual no defineix. |
| Infraestructura | La wiki descriu Ansible, pero no hi ha el repositori de provisionament per confirmar versions, dominis ni rollback. |
| Centre i zoom per URL (aclarit el 2026-12-17) | L'absencia de parametres de coordenades i zoom no implica que no es pugui alternar l'enquadrament a l'iframe. Configureu `static` i els valors fixos al backend, i afegiu `fitBoundsCentering=1` per activar el calcul dinamic. Vegeu [configuracio: centre i zoom a l'iframe](configuracio.md#centre-i-zoom-a-liframe) per a fonts i prioritats. |

Fonts: `../../community-maps-frontend/doc/data-model.md:13-19`, `../../community-maps-frontend/doc/security.md:9-25`, `../../documentacio.wiki/home/Community-Maps/Configuració-del-mapa-general.md:33-42`, `../../documentacio.wiki/home/DevOps/Deploy-community-maps-frontend.md:113-149`.

## Com respondre un dubte no resolt

1. Indiqueu que la font es contradictoria o incompleta.
2. Citeu el codi i la documentacio que divergeixen.
3. Especifiqueu la prova concreta necessaria: endpoint, configuracio o pantalla.
4. No proposeu canvis de produccio fins que la prova confirmi el comportament.
