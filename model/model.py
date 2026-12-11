from cmath import inf

import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G = nx.Graph()


    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.G.clear()
        magazzini = DAO.get_magazzino()
        rotte = DAO.get_rotta(year)
        if magazzini is None or rotte is None:
            return

        for id1, id2, peso in rotte:
            self.G.add_edge(magazzini[id1], magazzini[id2], peso=peso)



    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        pesi = [peso['peso'] for id1, id2, peso in self.G.edges(data=True)]
        if len(pesi) == 0:
            return None, None
        min_peso = min(pesi)
        max_peso = max(pesi)

        return min_peso, max_peso


    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        counter_min = 0
        counter_max = 0

        for id1, id2, peso in self.G.edges(data=True):
            if peso['peso'] < soglia:
                counter_min += 1
            elif peso['peso'] > soglia:
                counter_max += 1

        return counter_min, counter_max


    """Implementare la parte di ricerca del cammino minimo"""

    def _grafo_filtrato(self, soglia):
        H = nx.Graph()
        H.add_edges_from((u, v , peso) for u, v, peso in self.G.edges(data=True) if peso['peso'] > soglia)
        return H


    def cammino_minimo_nx(self, soglia):
        H = self._grafo_filtrato(soglia)
        peso_migliore = float(inf)
        cammino_minimo = []

        for partenza in H.nodes():
            for arrivo in H.nodes():
                if partenza == arrivo or nx.has_path(H, partenza, arrivo) is None:
                    continue

                for cammino in nx.shortest_simple_paths(H, partenza, arrivo, weight='peso'):
                    if len(cammino) >= 3: # Almeno 2 archi, quindi "cammino" deve avere dai 3 nodi in su
                        peso = nx.path_weight(H, cammino, weight='peso')
                        if peso < peso_migliore:
                            peso_migliore = peso
                            cammino_minimo = cammino
                        break # il primo valido e' il migliore per questa coppia perche'
                              # nx.shortest_simple_paths da' i cammini in ordine crescente di pesi,
                              # quindi il primo che trovo e' sicuramente quello con i pesi piu' bassi,
                              # quindi passo al successivo cammino con questo break che mi fa uscire dal for cammino...

        return cammino_minimo



    def cammino_minimo_ricorsione(self, soglia):
        H = self._grafo_filtrato(soglia)
        self.cammino_migliore = []
        self.peso_migliore = float(inf)

        for nodo in H.nodes():
            self.ricorsione(H, [nodo], 0)

        return self.cammino_migliore




    def ricorsione(self, H, parziale, peso):
        if peso >= self.peso_migliore: # caso in cui il peso non possa proprio piu' migliorare
            return

        if len(parziale) >= 3:
            self.peso_migliore = peso
            self.cammino_migliore = parziale
            return

        ultimo = parziale[-1]
        for vicino in H.neighbors(ultimo):
            if vicino in parziale:
                parziale.append(vicino)
                self.ricorsione(H, parziale, peso + H[ultimo][vicino]['peso']) # con H[ultimo][vicino]['peso'] aggiungo il peso dell'arco
                parziale.pop()                                                 # che va da ultimo a vicino per la prossima ricorsione (sto aggiornando il peso)

