from dataclasses import dataclass

@dataclass
class Tratte:
    id: int
    id_stazione_1: int
    id_stazione_2: int
    anno: int
    # Non mi servono tutti gli attributi delle tratte presenti nella tabella del DB

    def __eq__(self, other):
        return isinstance(other, Tratte) and self.id == other.id

    def __str__(self):
        return f"[{self.id}] {self.id_stazione_1} ({self.id_stazione_2})"

    def __repr__(self):
        return f"[{self.id}] {self.id_stazione_1} ({self.id_stazione_2})"

    def __hash__(self) -> int:
        return hash(self.id)