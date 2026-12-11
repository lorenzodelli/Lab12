import networkx as nx

from database.dao import DAO


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G = nx.Graph()
        self._id_map = {}

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.G.clear()
        self._id_map = {}
        magazzini = DAO.get_all_magazzini()
        for m in magazzini:
            self._id_map[m.id] = m
        fattori = {
            "autostrada": 1,
            "statale": 1.5,
            "sterrata": 2
        }
        rotte = DAO.get_rotte_fino_a(year)
        for id1, id2 , distanza, tipo_strada in rotte:
            u = self._id_map[id1]
            v = self._id_map[id2]
            peso = distanza * fattori[tipo_strada]
            self.G.add_edge(u, v, weight=peso)

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        if self.G.number_of_edges() == 0:
            return None, None
        pesi = []
        for u, v, data in self.G.edges(data=True):
            peso = data['weight']
            pesi.append(peso)
        return min(pesi), max(pesi)



    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        minori = 0
        maggiori = 0
        for u, v, data in self.G.edges(data=True):
            peso = data['weight']
            if peso < soglia:
                minori += 1
            elif peso > soglia:
                maggiori += 1
        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    def get_cammino_minimo_nx(self, soglia):
        G_filtrato = nx.Graph()
        for u , v  , data in self.G.edges(data=True):
            if data['weight'] > soglia:
                G_filtrato.add_edge(u, v, weight=data['weight'])
        cammino_migliore = []
        peso_minimo = float("inf")
        nodi = list(G_filtrato.nodes())
        for i in range(len(nodi)):
            for j in range(i + 1 , len(nodi)):
                partenza = nodi[i]
                arrivo = nodi[j]
                if not nx.has_path(G_filtrato, partenza, arrivo):
                    continue
                for cammino in nx.shortest_simple_paths(G_filtrato, partenza, arrivo, weight="weight"):
                    if len(cammino) >= 3:
                        peso = nx.path_weight(G_filtrato, cammino, weight="weight")
                        if peso < peso_minimo:
                            peso_minimo = peso
                            cammino_migliore = cammino
                        break
        return cammino_migliore


