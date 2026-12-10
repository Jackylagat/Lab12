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
    #TODO

