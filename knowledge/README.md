# Coneixement de Community Maps

Aquest directori es la base de coneixement operativa de Community Maps. Serveix per respondre preguntes sobre el sistema sense presentar documentacio historica com si fos comportament verificat.

## Consulta rapida

1. Comenceu per [arquitectura.md](arquitectura.md) per entendre els components i els fluxos.
2. Consulteu [configuracio.md](configuracio.md) per canviar el que veu o pot fer una persona al mapa.
3. Consulteu [api-i-dades.md](api-i-dades.md) per a contractes, payloads i models.
4. Consulteu [operacio.md](operacio.md) abans de desplegar, configurar secrets o administrar contingut.
5. Reviseu sempre [divergencies-i-validacions.md](divergencies-i-validacions.md) abans de donar una instruccio com a certa.

### Preguntes frequents

| Pregunta | Resposta i referencia |
|---|---|
| Es pot fixar centre i zoom a l'iframe o canviar l'enquadrament per URL? | Si: centre i zoom fixos al backend (`static`), i `fitBoundsCentering=1` per activar l'enquadrament dinamic per integracio. No s'accepten coordenades o zoom arbitraris per URL. Vegeu [configuracio: centre i zoom a l'iframe](configuracio.md#centre-i-zoom-a-liframe), amb exemples, prioritats i fonts. |

## Regla d'evidencia

Cada document usa una d'aquestes etiquetes:

| Etiqueta | Significat | Com s'ha de respondre |
|---|---|---|
| **Verificat** | El comportament surt del codi local analitzat. | Afirmar-lo amb la font de codi. |
| **Documentat** | Ho afirma la wiki o una guia, pero no s'ha revalidat al codi. | Citar la documentacio i indicar que s'ha de confirmar. |
| **Deduccio** | Inferencia basada en fonts verificades. | Explicar el raonament i no presentar-la com a fet. |
| **Pendent de validar** | No hi ha prou evidencia local o les fonts discrepen. | Dir-ho clarament i indicar com validar-ho. |

Les referencies de fitxer son relatives al document de `knowledge/` que les conté. La base es una fotografia inicial feta el 2026-08-11, amb revalidacions posteriors datades a les seccions corresponents; no substitueix proves contra una instancia Odoo ni contra produccio.

## Fonts i prioritat

1. Codi executable de `community-maps-backend/` i `community-maps-frontend/`.
2. Tests que confirmin el comportament.
3. `documentacio.wiki/` i `community-maps-frontend/doc/` com a context operatiu o historic.
4. Una instancia desplegada, logs i configuracio d'entorn, quan el dubte depengui de dades o infraestructura externa.

Quan una font d'ordre inferior contradigui el codi, preval el codi per descriure el comportament actual. Cal conservar la contradiccio a `divergencies-i-validacions.md`.

## Limit de l'analisi

No hi ha configuracio d'Ansible, fitxers `.env`, una base de dades Odoo, exemples de JSON Schema reals ni una instancia executable dins d'aquest espai. Per a secrets, permisos efectius, configuracio per comunitat i dades reals, el resultat ha de ser **pendent de validar** fins que es comprovi en l'entorn corresponent.
