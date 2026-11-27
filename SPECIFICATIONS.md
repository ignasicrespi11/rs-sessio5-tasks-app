# SPECIFICATIONS.md — Sistema Tasks_app (v2.0)

## 0. Historial de versions
| Versió | Sprint   | Elements incorporats |
|--------|----------|----------------------|
| v1.0   | Sprint 1 | US-01, US-02 · RF-01 a RF-04 · GS-01 a GS-03 (afegir i llistar tasques) |
| v2.0   | Sprint 2 | US-03 a US-06 · RF-05 a RF-16 · RNF-01 · GS-04 a GS-17 (data límit, modificar, completar, avisos CADUCADA/URGENT) |

## 1. Visió General
Tasks_app és una eina CLI lleugera per ajudar als estudiants a gestionar les seves tasques acadèmiques diàries.

## 2. User Stories (Històries d'Usuari)
### v1.0
- US-01: Com a estudiant, vull afegir una tasca amb títol i assignatura per recordar els meus deures.
- US-02: Com a estudiant, vull veure la llista de tasques pendents per organitzar el meu temps.

### v2.0
- US-03: Com a estudiant, vull indicar la data límit d'una tasca en donar-la d'alta per tal de saber fins quan tinc temps per fer-la.
- US-04: Com a estudiant, vull modificar qualsevol atribut d'una tasca a partir del seu ID per tal de corregir els errors que hagi comès en registrar-la.
- US-05: Com a estudiant, vull marcar una tasca com a completada per tal de distingir la feina feta de la feina pendent.
- US-06: Com a estudiant, vull que el llistat m'avisi de les tasques caducades i urgents per tal de prioritzar la feina més imminent.

## 3. Model de Dades (Mermaid)
```mermaid
classDiagram
    class Tasca {
        +int id
        +string títol
        +string assignatura
        +string estat
        +string data_limit
    }
```
- `estat` només pot prendre els valors `pendent` o `completada` (v2.0).
- `data_limit` és opcional: té format `YYYY-MM-DD` o és `null` si la tasca no té data límit (v2.0).

## 4. Requisits

### 4.1 Requisits funcionals v1.0
- RF-01 : El sistema tasks_app ha de guardar les tasques en un fitxer JSON de persistència local.
- RF-02 : Si el fitxer `data/tasks.json` no existeix, el sistema tasks_app ha de crear `data/tasks.json`  inicialitzat amb una llista JSON buida ([])
- RF-03 : El sistema tasks_app ha de proveir a l'estudiant la capacitat de crear una nova tasca amb estat 'pendent' mitjançant el comandament add --title <títol> --subject <assignatura>.
- RF-04: El sistema tasks_app ha de proveir a l'estudiant la capacitat de visualitzar totes les tasques registrades (incloent-hi el seu ID, títol, assignatura i estat) mitjançant el comandament list.

### 4.2 Requisits funcionals v2.0

**Data límit (US-03)**
- RF-05: El sistema tasks_app ha de proveir a l'estudiant la capacitat d'indicar la data límit d'una nova tasca mitjançant l'opció opcional `--due <YYYY-MM-DD>` del comandament add.
- RF-06: Si la data indicada a l'opció `--due` no té el format `YYYY-MM-DD` o no és una data de calendari vàlida, el sistema tasks_app ha de mostrar per pantalla el missatge `Error: la data límit ha de tenir el format YYYY-MM-DD` i no ha de modificar el fitxer `data/tasks.json`.

**Modificació de tasques (US-04)**
- RF-07: El sistema tasks_app ha de proveir a l'estudiant la capacitat de modificar el títol, l'assignatura, la data límit i l'estat d'una tasca registrada mitjançant el comandament `edit --id <ID>` acompanyat d'una o més de les opcions `--title <títol>`, `--subject <assignatura>`, `--due <YYYY-MM-DD>` i `--status <estat>`.
- RF-08: Quan l'estudiant modifiqui correctament una tasca, el sistema tasks_app ha de guardar els canvis a `data/tasks.json` i ha de mostrar per pantalla el missatge `Tasca [ID: <ID>] modificada amb èxit`.
- RF-09: Si l'ID indicat als comandaments edit o complete no correspon a cap tasca registrada, el sistema tasks_app ha de mostrar per pantalla el missatge `Error: no existeix cap tasca amb ID <ID>` i no ha de modificar el fitxer `data/tasks.json`.
- RF-10: Si l'estudiant executa el comandament edit sense cap opció d'atribut a modificar, el sistema tasks_app ha de mostrar per pantalla el missatge `Error: cal indicar almenys un atribut a modificar`.
- RF-11: Si el valor de l'opció `--status` és diferent de `pendent` i de `completada`, el sistema tasks_app ha de mostrar per pantalla el missatge `Error: l'estat ha de ser 'pendent' o 'completada'` i no ha de modificar el fitxer `data/tasks.json`.

**Completar tasques (US-05)**
- RF-12: El sistema tasks_app ha de proveir a l'estudiant la capacitat de canviar l'estat d'una tasca a `completada` mitjançant el comandament `complete --id <ID>`, mostrant per pantalla el missatge `Tasca [ID: <ID>] marcada com a completada`.
- RF-13: Si la tasca indicada al comandament complete ja té l'estat `completada`, el sistema tasks_app ha de mostrar per pantalla el missatge `La tasca [ID: <ID>] ja estava completada` sense modificar el fitxer `data/tasks.json`.

**Llistat amb avisos (US-06)**
- RF-14: En executar el comandament list, el sistema tasks_app ha de mostrar cada tasca amb data límit amb el format `[<id>] <títol> (<assignatura>) - estat: <estat> - data límit: <YYYY-MM-DD>`. Les tasques sense data límit s'han de continuar mostrant amb el format de la v1.0.
- RF-15: Si una tasca té l'estat `pendent` i la seva data límit és anterior a la data actual, el sistema tasks_app ha d'afegir el text ` [CADUCADA]` al final de la seva línia del llistat.
- RF-16: Si una tasca té l'estat `pendent` i la seva data límit està entre la data actual (inclosa) i 6 dies després de la data actual (inclòs), el sistema tasks_app ha d'afegir el text ` [URGENT]` al final de la seva línia del llistat.

### 4.3 Requisits no funcionals v2.0
- RNF-01: El sistema tasks_app ha de ser capaç de llegir fitxers `data/tasks.json` creats amb la v1.0 (sense l'atribut data_limit), tractant aquestes tasques com a tasques sense data límit.

## 5. Criteris d'acceptació i proves (Gherkin scenarios)

### 5.1 Escenaris v1.0
- GS-01: Creació correcta d'una tasca
  Atès que la base de dades JSON no conté encara tasques
  quan l'estudiant executa `python src/tasks_app.py add --title 'Pràctica 1' --subject 'RS'
  aleshores el sistema confirma `Tasca [ID: 1] creada amb èxit`
  i la tasca queda registrada al fitxer `data/tasks.json`.

- GS-02: Llistat de tasques quan `data/tasks.json` no conté registres
  Atès que la base de dades JSON no conté encara tasques
  quan l'estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra `Registre de tasques buit.`

- GS-03: Llistat de tasques quan data/tasks.json conté registres
  Atès que el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol          | assignatura | estat   |
    | 1  | Pràctica 1     | RS          | pendent |
    | 2  | Examen parcial | SO          | pendent |
  quan l'estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent"
    "[2] Examen parcial (SO) - estat: pendent"

### 5.2 Escenaris v2.0
Nota: als escenaris amb `<avui ± N>` la data es calcula a partir de la data actual del sistema, en format YYYY-MM-DD.

Per als escenaris GS-06 a GS-13, el fitxer `data/tasks.json` conté inicialment:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | null       |

- GS-04: Creació d'una tasca amb data límit (RF-05)
  Atès que la base de dades JSON no conté encara tasques
  quan l'estudiant executa `python src/tasks_app.py add --title 'Pràctica 2' --subject 'RS' --due 2026-12-15`
  aleshores el sistema mostra `Tasca [ID: 1] creada amb èxit`
  i la tasca queda registrada a `data/tasks.json` amb estat `pendent` i data límit `2026-12-15`.

- GS-05: Creació d'una tasca amb data límit en format incorrecte (RF-06)
  Atès que la base de dades JSON no conté encara tasques
  quan l'estudiant executa `python src/tasks_app.py add --title 'Pràctica 2' --subject 'RS' --due 15/12/2026`
  aleshores el sistema mostra `Error: la data límit ha de tenir el format YYYY-MM-DD`
  i el fitxer `data/tasks.json` continua sense tasques.

- GS-06: Modificació del títol d'una tasca (RF-07, RF-08)
  Atès que existeix la tasca amb ID 1
  quan l'estudiant executa `python src/tasks_app.py edit --id 1 --title 'Pràctica 1 revisada'`
  aleshores el sistema mostra `Tasca [ID: 1] modificada amb èxit`
  i en executar `list` es mostra `[1] Pràctica 1 revisada (RS) - estat: pendent`.

- GS-07: Modificació de diversos atributs alhora (RF-07, RF-08)
  Atès que existeix la tasca amb ID 1
  quan l'estudiant executa `python src/tasks_app.py edit --id 1 --subject 'SO' --due 2026-12-20`
  aleshores el sistema mostra `Tasca [ID: 1] modificada amb èxit`
  i la tasca 1 queda registrada amb assignatura `SO` i data límit `2026-12-20`, mantenint el títol `Pràctica 1`.

- GS-08: Modificació d'una tasca inexistent (RF-09)
  Atès que no existeix cap tasca amb ID 99
  quan l'estudiant executa `python src/tasks_app.py edit --id 99 --title 'X'`
  aleshores el sistema mostra `Error: no existeix cap tasca amb ID 99`
  i el fitxer `data/tasks.json` no es modifica.

- GS-09: Modificació sense indicar cap atribut (RF-10)
  Atès que existeix la tasca amb ID 1
  quan l'estudiant executa `python src/tasks_app.py edit --id 1`
  aleshores el sistema mostra `Error: cal indicar almenys un atribut a modificar`.

- GS-10: Modificació amb un estat no vàlid (RF-11)
  Atès que existeix la tasca amb ID 1
  quan l'estudiant executa `python src/tasks_app.py edit --id 1 --status 'feta'`
  aleshores el sistema mostra `Error: l'estat ha de ser 'pendent' o 'completada'`
  i la tasca 1 continua amb estat `pendent`.

- GS-11: Marcar una tasca com a completada (RF-12)
  Atès que existeix la tasca amb ID 1 amb estat `pendent`
  quan l'estudiant executa `python src/tasks_app.py complete --id 1`
  aleshores el sistema mostra `Tasca [ID: 1] marcada com a completada`
  i en executar `list` es mostra `[1] Pràctica 1 (RS) - estat: completada`.

- GS-12: Completar una tasca ja completada (RF-13)
  Atès que la tasca amb ID 1 té estat `completada`
  quan l'estudiant executa `python src/tasks_app.py complete --id 1`
  aleshores el sistema mostra `La tasca [ID: 1] ja estava completada`.

- GS-13: Completar una tasca inexistent (RF-09)
  Atès que no existeix cap tasca amb ID 99
  quan l'estudiant executa `python src/tasks_app.py complete --id 99`
  aleshores el sistema mostra `Error: no existeix cap tasca amb ID 99`.

- GS-14: Llistat d'una tasca amb data límit llunyana (RF-14)
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 3 (RS)` pendent amb data límit `<avui + 30>`
  quan l'estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra `[1] Pràctica 3 (RS) - estat: pendent - data límit: <avui + 30>` sense cap avís.

- GS-15: Llistat d'una tasca pendent caducada (RF-15)
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 3 (RS)` pendent amb data límit `<avui - 1>`
  quan l'estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra `[1] Pràctica 3 (RS) - estat: pendent - data límit: <avui - 1> [CADUCADA]`.

- GS-16: Esquema de l'escenari: límits de l'avís URGENT (RF-16)
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 3 (RS)` pendent amb data límit `<data>`
  quan l'estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra `[1] Pràctica 3 (RS) - estat: pendent - data límit: <data><avís>`.
  Exemples:
    | data       | avís        |
    | <avui + 0> | ` [URGENT]` |
    | <avui + 6> | ` [URGENT]` |
    | <avui + 7> | (cap avís)  |

- GS-17: Una tasca completada no mostra avisos (RF-15, RF-16)
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 3 (RS)` completada amb data límit `<avui - 1>`
  quan l'estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra `[1] Pràctica 3 (RS) - estat: completada - data límit: <avui - 1>` sense `[CADUCADA]` ni `[URGENT]`.
