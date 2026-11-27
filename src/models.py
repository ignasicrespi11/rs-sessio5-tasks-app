import json
from dataclasses import dataclass
from typing import Any


@dataclass
class Task:
    id: int
    titol: str
    assignatura: str
    estat: str = "pendent"
    data_limit: str | None = None

    def to_dict(self) -> dict[str, Any]:
        registre = {
            "id": self.id,
            "titol": self.titol,
            "assignatura": self.assignatura,
            "estat": self.estat,
        }
        if self.data_limit is not None:
            registre["data_limit"] = self.data_limit
        return registre

    @classmethod
    def from_dict(cls, dades: dict[str, Any]) -> "Task":
        limit = dades.get("data_limit")
        return cls(
            id=int(dades["id"]),
            titol=str(dades.get("titol", dades.get("title", ""))),
            assignatura=str(dades.get("assignatura", dades.get("subject", ""))),
            estat=str(dades.get("estat", dades.get("status", "pendent"))),
            data_limit=str(limit) if limit is not None else None,
        )

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False)

    @classmethod
    def from_json(cls, text: str) -> "Task":
        return cls.from_dict(json.loads(text))
