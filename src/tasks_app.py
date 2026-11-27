import argparse
import json
import os
import re
from datetime import date, timedelta
from pathlib import Path

try:
    from models import Task
except ModuleNotFoundError:
    from src.models import Task

FORMA_DATA = re.compile(r"\d{4}-\d{2}-\d{2}")
ESTATS_VALID = ("pendent", "completada")
AVIS_CADUCADA = " [CADUCADA]"
AVIS_URGENT = " [URGENT]"


def es_data_valida(data: str) -> bool:
    if not FORMA_DATA.fullmatch(data):
        return False
    try:
        date.fromisoformat(data)
    except ValueError:
        return False
    return True


def ruta_fitxer() -> Path:
    return Path(os.environ.get("TASKS_FILE", "data/tasks.json"))


def assegurar_fitxer() -> None:
    fitxer = ruta_fitxer()
    fitxer.parent.mkdir(parents=True, exist_ok=True)
    if not fitxer.exists():
        fitxer.write_text("[]\n", encoding="utf-8")


def carregar_tasques() -> list[Task]:
    assegurar_fitxer()
    dades = json.loads(ruta_fitxer().read_text(encoding="utf-8"))
    return [Task.from_dict(registre) for registre in dades]


def desar_tasques(tasques: list[Task]) -> None:
    assegurar_fitxer()
    registres = [tasca.to_dict() for tasca in tasques]
    contingut = json.dumps(registres, ensure_ascii=False, indent=2)
    ruta_fitxer().write_text(contingut + "\n", encoding="utf-8")


def afegir_tasca(
    titol: str, assignatura: str, data_limit: str | None = None
) -> None:
    if data_limit is not None and not es_data_valida(data_limit):
        print("Error: la data límit ha de tenir el format YYYY-MM-DD")
        return
    tasques = carregar_tasques()
    id_nou = max((tasca.id for tasca in tasques), default=0) + 1
    tasques.append(Task(id_nou, titol, assignatura, "pendent", data_limit))
    desar_tasques(tasques)
    print(f"Tasca [ID: {id_nou}] creada amb èxit")


def modificar_tasca(
    id_tasca: int,
    titol: str | None = None,
    assignatura: str | None = None,
    data_limit: str | None = None,
    estat: str | None = None,
) -> None:
    if titol is None and assignatura is None and data_limit is None and estat is None:
        print("Error: cal indicar almenys un atribut a modificar")
        return
    if estat is not None and estat not in ESTATS_VALID:
        print("Error: l'estat ha de ser 'pendent' o 'completada'")
        return
    if data_limit is not None and not es_data_valida(data_limit):
        print("Error: la data límit ha de tenir el format YYYY-MM-DD")
        return
    if not ruta_fitxer().exists():
        print(f"Error: no existeix cap tasca amb ID {id_tasca}")
        return
    tasques = carregar_tasques()
    tasca = next((registre for registre in tasques if registre.id == id_tasca), None)
    if tasca is None:
        print(f"Error: no existeix cap tasca amb ID {id_tasca}")
        return
    if titol is not None:
        tasca.titol = titol
    if assignatura is not None:
        tasca.assignatura = assignatura
    if data_limit is not None:
        tasca.data_limit = data_limit
    if estat is not None:
        tasca.estat = estat
    desar_tasques(tasques)
    print(f"Tasca [ID: {id_tasca}] modificada amb èxit")


def completar_tasca(id_tasca: int) -> None:
    if not ruta_fitxer().exists():
        print(f"Error: no existeix cap tasca amb ID {id_tasca}")
        return
    tasques = carregar_tasques()
    tasca = next((registre for registre in tasques if registre.id == id_tasca), None)
    if tasca is None:
        print(f"Error: no existeix cap tasca amb ID {id_tasca}")
        return
    if tasca.estat == "completada":
        print(f"La tasca [ID: {id_tasca}] ja estava completada")
        return
    tasca.estat = "completada"
    desar_tasques(tasques)
    print(f"Tasca [ID: {id_tasca}] marcada com a completada")


def avis_data_limit(tasca: Task) -> str:
    if tasca.estat != "pendent" or tasca.data_limit is None:
        return ""
    try:
        limit = date.fromisoformat(tasca.data_limit)
    except ValueError:
        return ""
    avui = date.today()
    if limit < avui:
        return AVIS_CADUCADA
    if limit <= avui + timedelta(days=6):
        return AVIS_URGENT
    return ""


def resum_tasques(tasques: list[Task]) -> None:
    pendents = sum(1 for tasca in tasques if tasca.estat == "pendent")
    completades = sum(1 for tasca in tasques if tasca.estat == "completada")
    caducades = 0
    urgents = 0
    for tasca in tasques:
        avis = avis_data_limit(tasca)
        if avis == AVIS_CADUCADA:
            caducades += 1
        elif avis == AVIS_URGENT:
            urgents += 1
    print(f"Total de tasques: {len(tasques)}")
    print(f"Pendents: {pendents}")
    print(f"Completades: {completades}")
    print(f"Caducades: {caducades}")
    print(f"Urgents: {urgents}")


def filtrar_per_assignatura(tasques: list[Task], assignatura: str) -> list[Task]:
    return [
        tasca
        for tasca in tasques
        if tasca.assignatura.casefold() == assignatura.casefold()
    ]


def filtrar_per_paraula_clau(tasques: list[Task], paraula: str) -> list[Task]:
    return [
        tasca for tasca in tasques if paraula.casefold() in tasca.titol.casefold()
    ]


def llistar_tasques(
    resum: bool = False,
    assignatura: str | None = None,
    paraula_clau: str | None = None,
) -> None:
    amb_filtres = assignatura is not None or paraula_clau is not None
    if resum and amb_filtres:
        print("Error: l'opció --summary no es pot combinar amb altres filtres")
        return
    tasques = carregar_tasques()
    if assignatura is not None:
        tasques = filtrar_per_assignatura(tasques, assignatura)
    if paraula_clau is not None:
        tasques = filtrar_per_paraula_clau(tasques, paraula_clau)
    if resum:
        resum_tasques(tasques)
        return
    if not tasques:
        if amb_filtres:
            print("Cap tasca coincideix amb els filtres indicats.")
        else:
            print("Registre de tasques buit.")
        return
    for tasca in tasques:
        linia = (
            f"[{tasca.id}] {tasca.titol} ({tasca.assignatura}) - estat: {tasca.estat}"
        )
        if tasca.data_limit is not None:
            linia += f" - data límit: {tasca.data_limit}"
        linia += avis_data_limit(tasca)
        print(linia)


def main() -> None:
    parser = argparse.ArgumentParser(description="Gestió de tasques acadèmiques.")
    subcomandes = parser.add_subparsers(dest="comanda", required=True)
    afegir = subcomandes.add_parser("add", help="Crea una nova tasca.")
    afegir.add_argument("--title", required=True, help="Títol de la tasca.")
    afegir.add_argument("--subject", required=True, help="Assignatura de la tasca.")
    afegir.add_argument("--due", help="Data límit (YYYY-MM-DD).")
    editor = subcomandes.add_parser("edit", help="Modifica una tasca.")
    editor.add_argument("--id", type=int, required=True, help="ID de la tasca.")
    editor.add_argument("--title", help="Nou títol de la tasca.")
    editor.add_argument("--subject", help="Nova assignatura de la tasca.")
    editor.add_argument("--due", help="Nova data límit (YYYY-MM-DD).")
    editor.add_argument("--status", help="Nou estat (pendent o completada).")
    completar = subcomandes.add_parser(
        "complete", help="Marca una tasca com a completada."
    )
    completar.add_argument("--id", type=int, required=True, help="ID de la tasca.")
    llista = subcomandes.add_parser("list", help="Mostra totes les tasques.")
    llista.add_argument("--summary", action="store_true", help="Mostra un resum.")
    llista.add_argument("--subject", help="Filtra per assignatura.")
    llista.add_argument("--keyword", help="Filtra per paraula clau del títol.")
    args = parser.parse_args()
    if args.comanda == "add":
        afegir_tasca(args.title, args.subject, args.due)
    elif args.comanda == "edit":
        modificar_tasca(args.id, args.title, args.subject, args.due, args.status)
    elif args.comanda == "complete":
        completar_tasca(args.id)
    elif args.comanda == "list":
        llistar_tasques(args.summary, args.subject, args.keyword)


if __name__ == "__main__":
    main()
