import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ARREL = Path(__file__).resolve().parent.parent


@pytest.fixture
def projecte(tmp_path):
    shutil.copytree(ARREL / "src", tmp_path / "src")
    return tmp_path


def executar(projecte, *arguments):
    return subprocess.run(
        [sys.executable, str(projecte / "src" / "tasks_app.py"), *arguments],
        cwd=projecte,
        capture_output=True,
        encoding="utf-8",
    )


def test_gs01_creacio_correcta(projecte):
    resultat = executar(projecte, "add", "--title", "Pràctica 1", "--subject", "RS")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Tasca [ID: 1] creada amb èxit"
    registres = json.loads((projecte / "data" / "tasks.json").read_text(encoding="utf-8"))
    assert registres == [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS", "estat": "pendent"}
    ]


def test_gs02_llistat_buit(projecte):
    resultat = executar(projecte, "list")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Registre de tasques buit."
    assert json.loads((projecte / "data" / "tasks.json").read_text(encoding="utf-8")) == []


def test_gs03_llistat_amb_registres(projecte):
    directori_dades = projecte / "data"
    directori_dades.mkdir()
    (directori_dades / "tasks.json").write_text(
        json.dumps(
            [
                {"id": 1, "titol": "Pràctica 1", "assignatura": "RS", "estat": "pendent"},
                {"id": 2, "titol": "Examen parcial", "assignatura": "SO", "estat": "pendent"},
            ],
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    resultat = executar(projecte, "list")

    assert resultat.returncode == 0
    assert resultat.stdout.strip().splitlines() == [
        "[1] Pràctica 1 (RS) - estat: pendent",
        "[2] Examen parcial (SO) - estat: pendent",
    ]
