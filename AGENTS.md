# AGENTS.md — Directives per a OpenCode

## Entorn i Stack Tècnic
- Llenguatge: Python 3.11+
- Interfície: Línia de comandes (CLI) amb mòdul `argparse` o `cmd`
- Manteniment de Dades: Fitxer JSON local (`data/tasks.json`)
- Dates: mòdul estàndard `datetime` (format `YYYY-MM-DD`)

## Comandes de Desenvolupament
- Executar aplicació: `python3 src/tasks_app.py <add|list|edit|complete> [opcions]`
- Modes de llistat: `list`, `list --summary`, `list --subject <assignatura>`, `list --keyword <paraula>`
- Executar tots els tests: `python3 -m pytest test`
- Executar test únic: `python3 -m pytest test/test_tasks_app.py`

## Convencions de Codi
- Estil: PEP8.
- Idioma del codi i comentaris: Català (mantenir consistència en noms de variables).
- Els missatges per pantalla han de coincidir exactament amb els de `SPECIFICATIONS.md`.

## Regles de Proves
- Cada escenari Gherkin (GS-xx) de `SPECIFICATIONS.md` ha de tenir com a mínim un test amb el seu identificador al nom (ex. `test_gs04_add_amb_data_limit`).
- Els tests MAI han d'escriure a `data/tasks.json`: usa `tmp_path` de pytest i la variable d'entorn `TASKS_FILE`.
- Les dates dels tests de `[CADUCADA]` i `[URGENT]` s'han de calcular relatives a `date.today()`, mai dates fixes.

## Regles de Gestió de Tasques (`TASKS.md`)
1. Llegeix `TASKS.md` i identifica la següent tasca amb estat `[ ]`.
2. Canvia l'estat de la tasca actual a `[/]` abans d'iniciar la codificació.
3. Executa ÚNICAMENT una sola tasca per torn.
4. Verifica que el codi compleixi els requisits i escenaris Gherkin de `SPECIFICATIONS.md`.
5. Quan estigui completada i verificada, canvia l'estat a `[x]`.
6. Atura't i demana confirmació a l'usuari abans de passar a la següent tasca.

## Restriccions de Desenvolupament
- No instal·lis llibreries externes no autoritzades (només biblioteca estàndard i `pytest`).
- Només pots modificar fitxers dins de `src/`, `test/` i `data/`, i l'estat de les tasques a `TASKS.md`.
- No modifiquis mai `SPECIFICATIONS.md` ni `AGENTS.md`.
- No trenquis els escenaris de versions anteriors: tots els tests existents han de continuar passant.
