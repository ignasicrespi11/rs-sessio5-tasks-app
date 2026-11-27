import argparse
import json
from pathlib import Path

try:
    from models import Task
except ModuleNotFoundError:
    from src.models import Task

FITXER_TASQUES = Path("data/tasks.json")


def assegurar_fitxer() -> None:
    FITXER_TASQUES.parent.mkdir(parents=True, exist_ok=True)
    if not FITXER_TASQUES.exists():
        FITXER_TASQUES.write_text("[]\n", encoding="utf-8")


def carregar_tasques() -> list[Task]:
    assegurar_fitxer()
    dades = json.loads(FITXER_TASQUES.read_text(encoding="utf-8"))
    return [Task.from_dict(registre) for registre in dades]


def desar_tasques(tasques: list[Task]) -> None:
    assegurar_fitxer()
    registres = [tasca.to_dict() for tasca in tasques]
    contingut = json.dumps(registres, ensure_ascii=False, indent=2)
    FITXER_TASQUES.write_text(contingut + "\n", encoding="utf-8")


def afegir_tasca(titol: str, assignatura: str) -> None:
    tasques = carregar_tasques()
    id_nou = max((tasca.id for tasca in tasques), default=0) + 1
    tasques.append(Task(id_nou, titol, assignatura, "pendent"))
    desar_tasques(tasques)
    print(f"Tasca [ID: {id_nou}] creada amb èxit")


def llistar_tasques() -> None:
    tasques = carregar_tasques()
    if not tasques:
        print("Registre de tasques buit.")
        return
    for tasca in tasques:
        print(f"[{tasca.id}] {tasca.titol} ({tasca.assignatura}) - estat: {tasca.estat}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Gestió de tasques acadèmiques.")
    subcomandes = parser.add_subparsers(dest="comanda", required=True)
    afegir = subcomandes.add_parser("add", help="Crea una nova tasca.")
    afegir.add_argument("--title", required=True, help="Títol de la tasca.")
    afegir.add_argument("--subject", required=True, help="Assignatura de la tasca.")
    subcomandes.add_parser("list", help="Mostra totes les tasques.")
    args = parser.parse_args()
    if args.comanda == "add":
        afegir_tasca(args.title, args.subject)
    elif args.comanda == "list":
        llistar_tasques()


if __name__ == "__main__":
    main()
