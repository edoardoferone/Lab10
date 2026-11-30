from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()

        self._nodes = DAO.get_all_filiali()
        if self._nodes is None:
            return

        id_map = {f.id: f for f in self._nodes}
        self.G.add_nodes_from(self._nodes)

        self._edges = DAO.get_collegamenti()
        if self._edges is None:
            return

        for row in self._edges:
            importo_medio = float(row["totale_importo"]) / row["num_bonifici"]
            if importo_medio >= threshold:
                u = id_map[row["f1"]]
                v = id_map[row["f2"]]
                if u != v:
                    self.G.add_edge(u, v, weight=importo_medio)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return list(self.G.edges(data=True))