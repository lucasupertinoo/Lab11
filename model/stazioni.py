from dataclasses import dataclass

@dataclass
class Stazioni:
    id: int
    nome: str
    localita: str
    # Non mi servono tutti gli attributi delle stazioni presenti nella tabella del DB

    def __eq__(self, other):
        return isinstance(other, Stazioni) and self.id == other.id

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

    def __repr__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

    def __hash__(self):
        return hash(self.id)
    # Stazioni deve essere hashable dato che devo costruire il grafo con le stazioni come nodi