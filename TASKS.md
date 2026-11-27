# TASKS.md - Tasks_app

## Increment 1: MVP - Creació i Llistat de Tasques
Objectiu: Tenir una versió CLI funcional per afegir i consultar tasques en JSON.

### Tasques d'Execució:
- [x] Tasca 1.1: Crear estructura de directoris (`src/`, `test/`, `data/`) i fitxer `data/tasks.json` inicial. (Requisits RF-01 i RF-02)
- [x] Tasca 1.2: Implementar model de dades `Task` a `src/models.py` amb mètodes de serialització JSON.
- [x] Tasca 1.3: Desenvolupar Tasks_app a `src/tasks_app.py` amb opcions `add` i `list`. (Requisits RF-03 i RF-04)
- [x] Tasca 1.4: Crear test d'integració a `test/test_tasks_app.py` segons els escenaris GS-01, GS-02 i GS-03.
- [x] Tasca 1.5: Validar execució amb OpenCode i verificar que tots els tests passen (`python3 -m pytest test`).

## Increment 2: Data límit, modificació, completar i avisos
Objectiu: Ampliar Tasks_app segons la v2.0 de SPECIFICATIONS.md (US-03 a US-06).

### Tasques d'Execució:
- [x] Tasca 2.1: Fer configurable la ruta del fitxer de dades amb la variable d'entorn `TASKS_FILE` (per defecte `data/tasks.json`) i adaptar `test/test_tasks_app.py` perquè usi un fitxer temporal. Verificar que GS-01 a GS-03 continuen passant. (Requisits RF-01, RF-02)
- [x] Tasca 2.2: Ampliar el model `Task` de `src/models.py` amb l'atribut opcional `data_limit`, llegint correctament tasques v1.0 sense aquest atribut. (Requisits RF-05, RNF-01)
- [x] Tasca 2.3: Afegir l'opció `--due` al comandament `add` amb validació del format YYYY-MM-DD. (Requisits RF-05, RF-06)
- [x] Tasca 2.4: Afegir a `test/test_tasks_app.py` els escenaris GS-04 i GS-05.
- [x] Tasca 2.5: Implementar el comandament `edit --id` amb les opcions `--title`, `--subject`, `--due` i `--status`. (Requisits RF-07, RF-08, RF-09, RF-10, RF-11)
- [x] Tasca 2.6: Afegir a `test/test_tasks_app.py` els escenaris GS-06 a GS-10.
- [x] Tasca 2.7: Implementar el comandament `complete --id`. (Requisits RF-09, RF-12, RF-13)
- [x] Tasca 2.8: Afegir a `test/test_tasks_app.py` els escenaris GS-11 a GS-13.
- [x] Tasca 2.9: Ampliar el comandament `list` per mostrar la data límit i els avisos `[CADUCADA]` i `[URGENT]`. (Requisits RF-14, RF-15, RF-16)
- [x] Tasca 2.10: Afegir a `test/test_tasks_app.py` els escenaris GS-14 a GS-17, amb dates relatives a la data actual.
- [x] Tasca 2.11: Validar que tots els tests passen (`python3 -m pytest test`), incloent-hi els escenaris v1.0 (GS-01 a GS-17).
