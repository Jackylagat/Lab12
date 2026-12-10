from dataclasses import dataclass


@dataclass
class Rotta:
    id : int
    id_magazzino1 : int
    id_magazzino2 : int
    distanza : int
    tipo_strada : str
    durata : float
    anno : int

    def __hash__(self):
        return hash(self.id)