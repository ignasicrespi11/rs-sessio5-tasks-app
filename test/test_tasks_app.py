import json
import os
import shutil
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

import pytest

ARREL = Path(__file__).resolve().parent.parent


@pytest.fixture
def projecte(tmp_path):
    shutil.copytree(ARREL / "src", tmp_path / "src")
    (tmp_path / "data").mkdir()
    return tmp_path


def fitxer_tasques(projecte):
    return projecte / "data" / "tasks.json"


def executar(projecte, *arguments):
    entorn = dict(os.environ)
    entorn["TASKS_FILE"] = str(fitxer_tasques(projecte))
    return subprocess.run(
        [sys.executable, str(projecte / "src" / "tasks_app.py"), *arguments],
        cwd=projecte,
        env=entorn,
        capture_output=True,
        encoding="utf-8",
    )


def preparar_tasca_inicial(projecte, estat="pendent"):
    fitxer_tasques(projecte).write_text(
        json.dumps(
            [
                {
                    "id": 1,
                    "titol": "Pràctica 1",
                    "assignatura": "RS",
                    "estat": estat,
                    "data_limit": None,
                }
            ],
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )


def preparar_tasca_amb_data(projecte, data_limit, estat="pendent"):
    fitxer_tasques(projecte).write_text(
        json.dumps(
            [
                {
                    "id": 1,
                    "titol": "Pràctica 3",
                    "assignatura": "RS",
                    "estat": estat,
                    "data_limit": data_limit,
                }
            ],
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )


def preparar_registre_v3(projecte):
    avui = date.today()
    fitxer_tasques(projecte).write_text(
        json.dumps(
            [
                {
                    "id": 1,
                    "titol": "Pràctica 1",
                    "assignatura": "RS",
                    "estat": "pendent",
                    "data_limit": (avui - timedelta(days=2)).isoformat(),
                },
                {
                    "id": 2,
                    "titol": "Pràctica 2",
                    "assignatura": "RS",
                    "estat": "pendent",
                    "data_limit": (avui + timedelta(days=3)).isoformat(),
                },
                {
                    "id": 3,
                    "titol": "Examen parcial",
                    "assignatura": "SO",
                    "estat": "completada",
                    "data_limit": (avui - timedelta(days=5)).isoformat(),
                },
                {
                    "id": 4,
                    "titol": "Lliurament final",
                    "assignatura": "GP",
                    "estat": "pendent",
                    "data_limit": (avui + timedelta(days=20)).isoformat(),
                },
                {
                    "id": 5,
                    "titol": "Llegir apunts",
                    "assignatura": "SO",
                    "estat": "pendent",
                    "data_limit": None,
                },
            ],
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )


def test_gs01_creacio_correcta(projecte):
    resultat = executar(projecte, "add", "--title", "Pràctica 1", "--subject", "RS")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Tasca [ID: 1] creada amb èxit"
    registres = json.loads(fitxer_tasques(projecte).read_text(encoding="utf-8"))
    assert registres == [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS", "estat": "pendent"}
    ]


def test_gs02_llistat_buit(projecte):
    resultat = executar(projecte, "list")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Registre de tasques buit."
    assert json.loads(fitxer_tasques(projecte).read_text(encoding="utf-8")) == []


def test_gs03_llistat_amb_registres(projecte):
    fitxer_tasques(projecte).write_text(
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


def test_gs04_creacio_amb_data_limit(projecte):
    resultat = executar(
        projecte, "add", "--title", "Pràctica 2", "--subject", "RS", "--due", "2026-12-15"
    )

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Tasca [ID: 1] creada amb èxit"
    registres = json.loads(fitxer_tasques(projecte).read_text(encoding="utf-8"))
    assert registres == [
        {
            "id": 1,
            "titol": "Pràctica 2",
            "assignatura": "RS",
            "estat": "pendent",
            "data_limit": "2026-12-15",
        }
    ]


def test_gs05_data_limit_format_incorrecte(projecte):
    resultat = executar(
        projecte, "add", "--title", "Pràctica 2", "--subject", "RS", "--due", "15/12/2026"
    )

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == (
        "Error: la data límit ha de tenir el format YYYY-MM-DD"
    )
    fitxer = fitxer_tasques(projecte)
    assert not fitxer.exists() or json.loads(fitxer.read_text(encoding="utf-8")) == []


def test_gs06_modificacio_del_titol(projecte):
    preparar_tasca_inicial(projecte)

    resultat = executar(
        projecte, "edit", "--id", "1", "--title", "Pràctica 1 revisada"
    )

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Tasca [ID: 1] modificada amb èxit"
    llistat = executar(projecte, "list")
    assert llistat.stdout.strip() == "[1] Pràctica 1 revisada (RS) - estat: pendent"


def test_gs07_modificacio_de_diversos_atributs(projecte):
    preparar_tasca_inicial(projecte)

    resultat = executar(
        projecte, "edit", "--id", "1", "--subject", "SO", "--due", "2026-12-20"
    )

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Tasca [ID: 1] modificada amb èxit"
    registres = json.loads(fitxer_tasques(projecte).read_text(encoding="utf-8"))
    assert registres == [
        {
            "id": 1,
            "titol": "Pràctica 1",
            "assignatura": "SO",
            "estat": "pendent",
            "data_limit": "2026-12-20",
        }
    ]


def test_gs08_modificacio_duna_tasca_inexistent(projecte):
    preparar_tasca_inicial(projecte)
    abans = fitxer_tasques(projecte).read_text(encoding="utf-8")

    resultat = executar(projecte, "edit", "--id", "99", "--title", "X")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Error: no existeix cap tasca amb ID 99"
    assert fitxer_tasques(projecte).read_text(encoding="utf-8") == abans


def test_gs09_modificacio_sense_atributs(projecte):
    preparar_tasca_inicial(projecte)

    resultat = executar(projecte, "edit", "--id", "1")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Error: cal indicar almenys un atribut a modificar"


def test_gs10_modificacio_amb_estat_no_valid(projecte):
    preparar_tasca_inicial(projecte)
    abans = fitxer_tasques(projecte).read_text(encoding="utf-8")

    resultat = executar(projecte, "edit", "--id", "1", "--status", "feta")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == (
        "Error: l'estat ha de ser 'pendent' o 'completada'"
    )
    assert fitxer_tasques(projecte).read_text(encoding="utf-8") == abans


def test_gs11_marcar_tasca_completada(projecte):
    preparar_tasca_inicial(projecte)

    resultat = executar(projecte, "complete", "--id", "1")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Tasca [ID: 1] marcada com a completada"
    llistat = executar(projecte, "list")
    assert llistat.stdout.strip() == "[1] Pràctica 1 (RS) - estat: completada"


def test_gs12_completar_tasca_ja_completada(projecte):
    preparar_tasca_inicial(projecte, "completada")
    abans = fitxer_tasques(projecte).read_text(encoding="utf-8")

    resultat = executar(projecte, "complete", "--id", "1")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "La tasca [ID: 1] ja estava completada"
    assert fitxer_tasques(projecte).read_text(encoding="utf-8") == abans


def test_gs13_completar_tasca_inexistent(projecte):
    preparar_tasca_inicial(projecte)
    abans = fitxer_tasques(projecte).read_text(encoding="utf-8")

    resultat = executar(projecte, "complete", "--id", "99")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Error: no existeix cap tasca amb ID 99"
    assert fitxer_tasques(projecte).read_text(encoding="utf-8") == abans


def test_gs14_llistat_amb_data_llunyana(projecte):
    data = (date.today() + timedelta(days=30)).isoformat()
    preparar_tasca_amb_data(projecte, data)

    resultat = executar(projecte, "list")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == (
        f"[1] Pràctica 3 (RS) - estat: pendent - data límit: {data}"
    )


def test_gs15_llistat_tasca_caducada(projecte):
    data = (date.today() - timedelta(days=1)).isoformat()
    preparar_tasca_amb_data(projecte, data)

    resultat = executar(projecte, "list")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == (
        f"[1] Pràctica 3 (RS) - estat: pendent - data límit: {data} [CADUCADA]"
    )


@pytest.mark.parametrize(
    ("dies", "avis"),
    [(0, " [URGENT]"), (6, " [URGENT]"), (7, "")],
)
def test_gs16_limits_avís_urgent(projecte, dies, avis):
    data = (date.today() + timedelta(days=dies)).isoformat()
    preparar_tasca_amb_data(projecte, data)

    resultat = executar(projecte, "list")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == (
        f"[1] Pràctica 3 (RS) - estat: pendent - data límit: {data}{avis}"
    )


def test_gs17_tasca_completada_sense_avisos(projecte):
    data = (date.today() - timedelta(days=1)).isoformat()
    preparar_tasca_amb_data(projecte, data, "completada")

    resultat = executar(projecte, "list")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == (
        f"[1] Pràctica 3 (RS) - estat: completada - data límit: {data}"
    )


def test_gs18_resum_registre_amb_tasques(projecte):
    preparar_registre_v3(projecte)

    resultat = executar(projecte, "list", "--summary")

    assert resultat.returncode == 0
    assert resultat.stdout.strip().splitlines() == [
        "Total de tasques: 5",
        "Pendents: 4",
        "Completades: 1",
        "Caducades: 1",
        "Urgents: 1",
    ]


def test_gs19_resum_registre_buit(projecte):
    resultat = executar(projecte, "list", "--summary")

    assert resultat.returncode == 0
    assert resultat.stdout.strip().splitlines() == [
        "Total de tasques: 0",
        "Pendents: 0",
        "Completades: 0",
        "Caducades: 0",
        "Urgents: 0",
    ]


def test_gs20_llistat_filtrat_per_assignatura(projecte):
    preparar_registre_v3(projecte)
    avui = date.today()

    resultat = executar(projecte, "list", "--subject", "RS")

    assert resultat.returncode == 0
    assert resultat.stdout.strip().splitlines() == [
        f"[1] Pràctica 1 (RS) - estat: pendent - data límit: "
        f"{(avui - timedelta(days=2)).isoformat()} [CADUCADA]",
        f"[2] Pràctica 2 (RS) - estat: pendent - data límit: "
        f"{(avui + timedelta(days=3)).isoformat()} [URGENT]",
    ]


def test_gs21_filtre_assignatura_sense_distingir_maiuscules(projecte):
    preparar_registre_v3(projecte)
    avui = date.today()

    resultat = executar(projecte, "list", "--subject", "so")

    assert resultat.returncode == 0
    assert resultat.stdout.strip().splitlines() == [
        f"[3] Examen parcial (SO) - estat: completada - data límit: "
        f"{(avui - timedelta(days=5)).isoformat()}",
        "[5] Llegir apunts (SO) - estat: pendent",
    ]


def test_gs22_llistat_filtrat_per_paraula_clau(projecte):
    preparar_registre_v3(projecte)
    avui = date.today()

    resultat = executar(projecte, "list", "--keyword", "pràctica")

    assert resultat.returncode == 0
    assert resultat.stdout.strip().splitlines() == [
        f"[1] Pràctica 1 (RS) - estat: pendent - data límit: "
        f"{(avui - timedelta(days=2)).isoformat()} [CADUCADA]",
        f"[2] Pràctica 2 (RS) - estat: pendent - data límit: "
        f"{(avui + timedelta(days=3)).isoformat()} [URGENT]",
    ]


def test_gs23_combinacio_de_filtres(projecte):
    preparar_registre_v3(projecte)
    avui = date.today()

    resultat = executar(projecte, "list", "--subject", "RS", "--keyword", "2")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == (
        f"[2] Pràctica 2 (RS) - estat: pendent - data límit: "
        f"{(avui + timedelta(days=3)).isoformat()} [URGENT]"
    )


def test_gs24_filtre_sense_resultats(projecte):
    preparar_registre_v3(projecte)

    resultat = executar(projecte, "list", "--subject", "TDIW")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == "Cap tasca coincideix amb els filtres indicats."


def test_gs25_resum_combinat_amb_filtre(projecte):
    preparar_registre_v3(projecte)

    resultat = executar(projecte, "list", "--summary", "--subject", "RS")

    assert resultat.returncode == 0
    assert resultat.stdout.strip() == (
        "Error: l'opció --summary no es pot combinar amb altres filtres"
    )
