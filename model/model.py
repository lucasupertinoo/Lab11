import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        stazioni = DAO.get_stazioni(year)  # Prendo dal DAO il materiale per nodi e archi
        tratte = DAO.get_tratte(year)
        self.G.clear()  # Prima cosa pulisco il grafo

        if stazioni is None or tratte is None:
            return

        mappa_id_stazioni = {s.id: s for s in stazioni}
        for stazione in stazioni:
            if stazione not in self.G:
                self.G.add_node(stazione)
        # Il controllo sull'anno è già stato fatto nella query

        for tratta in tratte:
            s1 = mappa_id_stazioni.get(tratta.id_stazione_1)
            s2 = mappa_id_stazioni.get(tratta.id_stazione_2)
            if s1 is not None and s2 is not None:
                self.G.add_edge(s1, s2)
        # Il controllo sull'anno è già stato fatto nella query

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        num_nodi = self.G.number_of_nodes()
        return num_nodi

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        grado = self.G.degree(node)
        return grado

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        num_comp_conn = nx.number_connected_components(self.G)
        return num_comp_conn

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        # TECNICA I
        # Commento la tecnica più breve:
        """
        reachable = [nodo for nodo in nx.bfs_tree(self.G, start) if nodo != start]
        """
        # Calcola i nodi raggiungibili da `start` tramite visita BFS di NetworkX
        # ed esclude il nodo di partenza `start` dall'elenco restituito.

        # TECNICA II: algoritmo ricorsivo DFS

        visitati = {start}      # Come prima cosa mi metto il punto di partenza nei visitati

        def dfs(nodo):
            res = []
            for v in self.G.neighbors(nodo):    # Prendo i vicini del nodo
                if v not in visitati:
                    visitati.add(v)
                    res.append(v)
                    res.extend(dfs(v))      # Aggiungo a res i vicini ottenuti richiamando ricorsivamente la funzione
                                            # All'interno della richiamata di dfs passo v che sarebbero i vicini del nodo (uno alla volta)
                                            # Quando sono finiti si attiva il return e torna indietro
            return res

        reachable_dfs = dfs(start)
        return reachable_dfs



