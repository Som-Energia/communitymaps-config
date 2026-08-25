# Operacio i administracio

## Publicar un lloc

1. Creeu o editeu un `crm.team` de tipus `map_place` amb mapa, categoria, presentador, coordenades i interaccio.
2. Comproveu que les relacions escollides estan permeses pel mapa.
3. Executeu l'accio de publicacio. Un lloc en esborrany no surt a l'API de llista.
4. Obriu la URL publica del mapa i valideu marcador, detall, enllac/formulari i filtres.

Fonts: `../../community-maps-backend/community_maps/models/cm_place.py:240-267`, `../../community-maps-backend/community_maps/models/cm_place.py:524-536`, `../../community-maps-backend/community_maps/views/cm_place.xml:125-160`.

## Gestionar una proposta

1. Reviseu la proposta i la submission CRM creada pel formulari public.
2. Convertiu-la a `map_place` amb l'accio administrativa quan sigui procedent.
3. Completeu la configuracio que falti i publiqueu-la separadament.

La conversio no publica automaticament. Font: `../../community-maps-backend/community_maps/models/cm_place.py:524-532`.

## Crowdfunding

**Verificat.** El backend admet `none`, `invoicing_amount` i `submission_amount`; el progres pot calcular-se per la suma de `planned_revenue` de les submissions o per nombre de submissions. El codi local no prova que siguin imports facturats.

Fonts: `../../community-maps-backend/community_maps/models/cm_map.py:23-25`, `../../community-maps-backend/community_maps/models/cm_utils.py:5-11`, `../../community-maps-backend/community_maps/models/cm_place.py:193-226`.

**Documentat, pendent de validar.** La wiki descriu llindars de notificacio i plantilles de correu, pero el codi local te limitacions conegudes en aquest flux. Abans de configurar avisos, reviseu la seccio corresponent a `divergencies-i-validacions.md` i proveu cada llindar. Font documental: `../../documentacio.wiki/(Functional-area:-Map-Place)-Feature:-crowdfunding-automatic-email-notifications.md:20-72`.

## Desplegament

**Documentat, pendent de validar.** La wiki descriu provisionament Ansible amb Nginx, Let's Encrypt, Vault i releases amb symlink `current`; no hi ha el repositori de provisionament en aquest espai per confirmar-ho.

Font: `../../documentacio.wiki/home/DevOps/Deploy-community-maps-frontend.md:38-149`.

Per donar instruccions de desplegament, demaneu o consulteu el repositori d'infraestructura, l'inventari i la configuracio real d'entorn. No deduiu noms de secrets de la wiki: el codi actual del frontend requereix `{COMMUNITY}_HOST` i `{COMMUNITY}_SECRET_TOKEN`.

## Verificacio minima de canvi

1. Comproveu la configuracio del mapa amb `GET .../config` a traves del BFF.
2. Comproveu que la llista nomes retorna els llocs esperats.
3. Proveu cada filtre visible, cerca, popup i enllac extern.
4. Envieu un formulari de prova i verifiqueu el `crm.lead` i les metadades a Odoo.
5. Si hi ha iframe, valideu el comportament des del domini host real.

El frontend ofereix `npm run lint`, `npm run tsc`, `npm test` i `npm run build`. Fonts: `../../community-maps-frontend/package.json:5-13`, `../../community-maps-frontend/jest.config.js:1-44`.
