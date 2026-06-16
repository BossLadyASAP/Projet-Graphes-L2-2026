"""
graphe.py — Construction et visualisation du graphe
Partie 1 : Modélisation du graphe
Projet : Planification d'examens par coloration de graphes
"""

import networkx as nx
import matplotlib.pyplot as plt
from donnees_test import UES, ETUDIANTS, EFFECTIFS_UES


class GrapheExamens:
    """
    Classe pour construire et gérer le graphe de conflits entre UEs.
    Chaque sommet représente une UE, une arête existe si deux UEs partagent des étudiants.
    """

    def __init__(self):
        """
        Initialise le graphe et construit la matrice et liste d'adjacence.
        """
        self.ues = list(UES.keys())
        self.n = len(self.ues)  # Nombre de sommets
        
        # Construction de la matrice d'adjacence
        self.matrice_adjacence = [[0] * self.n for _ in range(self.n)]
        
        # Construction de la liste d'adjacence
        self.liste_adjacence = {ue: [] for ue in self.ues}
        
        # Graphe NetworkX pour visualisation
        self.graphe_nx = nx.Graph()
        self.graphe_nx.add_nodes_from(self.ues)
        
        # Construire les connexions
        self._construire_graphe()

    def _construire_graphe(self):
        """
        Construit le graphe en ajoutant des arêtes entre les UEs qui partagent des étudiants.
        """
        # Créer un mapping UE -> liste d'étudiants
        ue_to_etudiants = {ue: [] for ue in self.ues}
        
        for etu_id, etu_data in ETUDIANTS.items():
            for ue in etu_data['ues']:
                ue_to_etudiants[ue].append(etu_id)
        
        # Ajouter des arêtes entre UEs qui partagent des étudiants
        for i, ue1 in enumerate(self.ues):
            for j, ue2 in enumerate(self.ues):
                if i < j:
                    etudiants_ue1 = set(ue_to_etudiants[ue1])
                    etudiants_ue2 = set(ue_to_etudiants[ue2])
                    
                    # S'il y a des étudiants en commun
                    if etudiants_ue1 & etudiants_ue2:
                        self.matrice_adjacence[i][j] = 1
                        self.matrice_adjacence[j][i] = 1
                        
                        self.liste_adjacence[ue1].append(ue2)
                        self.liste_adjacence[ue2].append(ue1)
                        
                        self.graphe_nx.add_edge(ue1, ue2)

    def afficher_matrice_adjacence(self):
        """
        Affiche la matrice d'adjacence de manière lisible.
        """
        print("\n=== MATRICE D'ADJACENCE ===")
        print("    ", end="")
        for ue in self.ues:
            print(f"{ue:5}", end="")
        print()
        
        for i, ue in enumerate(self.ues):
            print(f"{ue:3}", end="")
            for j in range(self.n):
                print(f"{self.matrice_adjacence[i][j]:5}", end="")
            print()

    def afficher_liste_adjacence(self):
        """
        Affiche la liste d'adjacence.
        """
        print("\n=== LISTE D'ADJACENCE ===")
        for ue in self.ues:
            voisins = ", ".join(self.liste_adjacence[ue]) if self.liste_adjacence[ue] else "Aucun"
            print(f"{ue}: {voisins}")

    def calculer_degres(self):
        """
        Calcule et retourne le degré de chaque sommet.
        
        Retour:
            dict: Dictionnaire {UE: degré}
        """
        degres = {}
        for ue in self.ues:
            degres[ue] = len(self.liste_adjacence[ue])
        return degres

    def afficher_statistiques(self):
        """
        Affiche les statistiques du graphe.
        """
        degres = self.calculer_degres()
        
        print("\n=== STATISTIQUES DU GRAPHE ===")
        print(f"Nombre de sommets (UEs): {self.n}")
        print(f"Nombre d'arêtes: {self.graphe_nx.number_of_edges()}")
        print(f"Degré moyen: {sum(degres.values()) / len(degres):.2f}")
        print(f"Degré maximum: {max(degres.values())}")
        print(f"Degré minimum: {min(degres.values())}")
        
        print("\nDegrés des sommets:")
        for ue in sorted(self.ues):
            print(f"  {ue}: {degres[ue]}")

    def visualiser_graphe(self, nom_fichier='graphe.png'):
        """
        Visualise et sauvegarde le graphe avec une mise en page circulaire.
        
        Args:
            nom_fichier (str): Nom du fichier PNG de sortie
        """
        plt.figure(figsize=(12, 10))
        
        # Disposition circulaire
        pos = nx.spring_layout(self.graphe_nx, k=2, iterations=50, seed=42)
        
        # Tracer les nœuds
        nx.draw_networkx_nodes(
            self.graphe_nx, pos, 
            node_color='lightblue',
            node_size=2000,
            edgecolors='black',
            linewidths=2
        )
        
        # Tracer les arêtes
        nx.draw_networkx_edges(
            self.graphe_nx, pos,
            width=2,
            alpha=0.6
        )
        
        # Tracer les étiquettes
        nx.draw_networkx_labels(
            self.graphe_nx, pos,
            font_size=10,
            font_weight='bold'
        )
        
        plt.title("Graphe de Conflits entre Unités d'Enseignement", fontsize=14, fontweight='bold')
        plt.axis('off')
        plt.tight_layout()
        
        plt.savefig(nom_fichier, dpi=300, bbox_inches='tight')
        print(f"\nGraphe sauvegardé dans: {nom_fichier}")
        plt.close()

    def obtenir_adjacence_dict(self):
        """
        Retourne le graphe sous forme de dictionnaire d'adjacence.
        
        Retour:
            dict: Dictionnaire d'adjacence
        """
        return self.liste_adjacence.copy()


if __name__ == "__main__":
    # Test du module
    print("[PARTIE 1] Modélisation du graphe\n")
    
    graphe = GrapheExamens()
    
    graphe.afficher_matrice_adjacence()
    graphe.afficher_liste_adjacence()
    graphe.afficher_statistiques()
    graphe.visualiser_graphe('graphe_conflicts.png')
    
    print("\n✓ Module graphe.py testé avec succès")
