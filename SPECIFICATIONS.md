# SPECIFICATIONS.md — Sistema Tasks_app (v3.0)

## 0. Historial de versions
| Versió | Sprint   | Elements incorporats |
|--------|----------|----------------------|
| v1.0   | Sprint 1 | US-01, US-02 · RF-01 a RF-04 · GS-01 a GS-03 (afegir i llistar tasques) |
| v2.0   | Sprint 2 | US-03 a US-06 · RF-05 a RF-16 · RNF-01 · GS-04 a GS-17 (data límit, modificar, completar, avisos CADUCADA/URGENT) |
| v3.0   | Sprint 3 | US-07 a US-09 · RF-17 a RF-24 · GS-18 a GS-25 (modes de llistat: resum, filtre per assignatura, filtre per paraula clau) |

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

### v3.0
- US-07: Com a estudiant, vull veure un resum amb el nombre de tasques totals, pendents, completades, caducades i urgents per tal de conèixer d'un cop d'ull l'estat de la meva feina.
- US-08: Com a estudiant, vull llistar només les tasques d'una assignatura per tal de centrar-me en una matèria concreta.
- US-09: Com a estudiant, vull llistar només les tasques que continguin una paraula clau al títol per tal de trobar ràpidament una tasca concreta.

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

### 4.3 Requisits funcionals v3.0

**Resum del registre (US-07)**
- RF-17: El sistema tasks_app ha de proveir a l'estudiant la capacitat de visualitzar un resum del registre de tasques mitjançant el comandament `list --summary`, mostrant per pantalla exactament les línies següents:
  ```
  Total de tasques: <n>
  Pendents: <n>
  Completades: <n>
  Caducades: <n>
  Urgents: <n>
  ```
- RF-18: En calcular el resum, el sistema tasks_app ha de comptar com a caducades i com a urgents només les tasques amb estat `pendent` que compleixin les condicions de RF-15 i RF-16, respectivament.

**Filtres de llistat (US-08, US-09)**
- RF-19: El sistema tasks_app ha de proveir a l'estudiant la capacitat de visualitzar només les tasques d'una assignatura mitjançant el comandament `list --subject <assignatura>`, sense distingir entre majúscules i minúscules en la comparació del nom de l'assignatura.
- RF-20: El sistema tasks_app ha de proveir a l'estudiant la capacitat de visualitzar només les tasques el títol de les quals contingui una paraula clau mitjançant el comandament `list --keyword <paraula>`, sense distingir entre majúscules i minúscules.
- RF-21: Si l'estudiant indica alhora les opcions `--subject` i `--keyword`, el sistema tasks_app ha de mostrar només les tasques que compleixin les dues condicions.
- RF-22: Si cap tasca compleix els filtres indicats, el sistema tasks_app ha de mostrar per pantalla el missatge `Cap tasca coincideix amb els filtres indicats.`
- RF-23: Si l'estudiant combina l'opció `--summary` amb `--subject` o amb `--keyword`, el sistema tasks_app ha de mostrar per pantalla el missatge `Error: l'opció --summary no es pot combinar amb altres filtres`.
- RF-24: El sistema tasks_app ha de mostrar les tasques filtrades amb el mateix format i els mateixos avisos que el comandament list (RF-14, RF-15 i RF-16).

### 4.4 Requisits no funcionals v2.0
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

### 5.3 Escenaris v3.0
Per als escenaris GS-18 i GS-20 a GS-25, el fitxer `data/tasks.json` conté inicialment:
    | id | títol            | assignatura | estat      | data_limit |
    | 1  | Pràctica 1       | RS          | pendent    | <avui - 2> |
    | 2  | Pràctica 2       | RS          | pendent    | <avui + 3> |
    | 3  | Examen parcial   | SO          | completada | <avui - 5> |
    | 4  | Lliurament final | GP          | pendent    | <avui + 20> |
    | 5  | Llegir apunts    | SO          | pendent    | null       |

- GS-18: Resum d'un registre amb tasques (RF-17, RF-18)
  Atès que el fitxer `data/tasks.json` conté les tasques de la taula inicial
  quan l'estudiant executa `python src/tasks_app.py list --summary`
  aleshores el sistema mostra per pantalla:
    "Total de tasques: 5"
    "Pendents: 4"
    "Completades: 1"
    "Caducades: 1"
    "Urgents: 1"

- GS-19: Resum d'un registre buit (RF-17)
  Atès que la base de dades JSON no conté encara tasques
  quan l'estudiant executa `python src/tasks_app.py list --summary`
  aleshores el sistema mostra `Total de tasques: 0`
  i mostra el valor `0` a les línies de pendents, completades, caducades i urgents.

- GS-20: Llistat filtrat per assignatura (RF-19, RF-24)
  Atès que el fitxer `data/tasks.json` conté les tasques de la taula inicial
  quan l'estudiant executa `python src/tasks_app.py list --subject RS`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent - data límit: <avui - 2> [CADUCADA]"
    "[2] Pràctica 2 (RS) - estat: pendent - data límit: <avui + 3> [URGENT]"
  i no mostra cap tasca d'altres assignatures.

- GS-21: Filtre per assignatura sense distingir majúscules (RF-19)
  Atès que el fitxer `data/tasks.json` conté les tasques de la taula inicial
  quan l'estudiant executa `python src/tasks_app.py list --subject so`
  aleshores el sistema mostra per pantalla:
    "[3] Examen parcial (SO) - estat: completada - data límit: <avui - 5>"
    "[5] Llegir apunts (SO) - estat: pendent"

- GS-22: Llistat filtrat per paraula clau (RF-20, RF-24)
  Atès que el fitxer `data/tasks.json` conté les tasques de la taula inicial
  quan l'estudiant executa `python src/tasks_app.py list --keyword pràctica`
  aleshores el sistema mostra només les tasques amb ID 1 i 2.

- GS-23: Combinació de filtres (RF-21)
  Atès que el fitxer `data/tasks.json` conté les tasques de la taula inicial
  quan l'estudiant executa `python src/tasks_app.py list --subject RS --keyword 2`
  aleshores el sistema mostra només `[2] Pràctica 2 (RS) - estat: pendent - data límit: <avui + 3> [URGENT]`.

- GS-24: Filtre sense resultats (RF-22)
  Atès que el fitxer `data/tasks.json` conté les tasques de la taula inicial
  quan l'estudiant executa `python src/tasks_app.py list --subject TDIW`
  aleshores el sistema mostra `Cap tasca coincideix amb els filtres indicats.`

- GS-25: Resum combinat amb un filtre (RF-23)
  Atès que el fitxer `data/tasks.json` conté les tasques de la taula inicial
  quan l'estudiant executa `python src/tasks_app.py list --summary --subject RS`
  aleshores el sistema mostra `Error: l'opció --summary no es pot combinar amb altres filtres`.
