"""
coloration.py — Implémentation des algorithmes de coloration de graphe
Partie 2 : Welsh-Powell et DSATUR
Projet : Planification d'examens par coloration de graphes
"""

import time
from graphe import GrapheExamens


class ColorationGraphe:
    """
    Classe implémentant les algorithmes Welsh-Powell et DSATUR pour colorier un graphe.
    """

    def __init__(self, graphe):
        """
        Initialise le module de coloration.
        
        Args:
            graphe (GrapheExamens): Instance du graphe à colorier
        """
        self.graphe = graphe
        self.coloration_wp = None
        self.coloration_dsatur = None
        self.temps_wp = None
        self.temps_dsatur = None
        self.nb_couleurs_wp = None
        self.nb_couleurs_dsatur = None

    def welsh_powell(self):
        """
        Algorithme Welsh-Powell : colore le graphe en triant les sommets par degré décroissant.
        
        Retour:
            dict: Dictionnaire {UE: couleur}
        """
        debut = time.time()
        
        # Calculer les degrés
        degres = self.graphe.calculer_degres()
        
        # Trier les UEs par degré décroissant
        ues_triees = sorted(self.graphe.ues, key=lambda ue: degres[ue], reverse=True)
        
        # Initialiser la coloration
        coloration = {}
        couleur_disponible = {ue: set(range(len(self.graphe.ues))) for ue in self.graphe.ues}
        
        # Colorier les sommets
        couleur_courante = 0
        sommets_non_colories = set(ues_triees)
        
        while sommets_non_colories:
            # Prendre le premier sommet non colorié
            sommet = ues_triees[[ue for ue in ues_triees if ue in sommets_non_colories].index(ues_triees[[ue for ue in ues_triees if ue in sommets_non_colories][0]])]
            sommets_a_colorier = [sommet]
            coloration[sommet] = couleur_courante
            sommets_non_colories.remove(sommet)
            
            # Essayer de colorier les autres sommets avec la même couleur
            for autre_sommet in list(sommets_non_colories):
                peut_utiliser_couleur = True
                
                # Vérifier que aucun voisin n'a déjà cette couleur
                for voisin in self.graphe.liste_adjacence[autre_sommet]:
                    if voisin in coloration and coloration[voisin] == couleur_courante:
                        peut_utiliser_couleur = False
                        break
                
                if peut_utiliser_couleur:
                    coloration[autre_sommet] = couleur_courante
                    sommets_non_colories.remove(autre_sommet)
            
            couleur_courante += 1
        
        self.coloration_wp = coloration
        self.nb_couleurs_wp = max(coloration.values()) + 1
        self.temps_wp = time.time() - debut
        
        return coloration

    def dsatur(self):
        """
        Algorithme DSATUR : colore le graphe en sélectionnant à chaque étape le sommet
        avec le degré de saturation maximal.
        
        Retour:
            dict: Dictionnaire {UE: couleur}
        """
        debut = time.time()
        
        coloration = {}
        couleur_courante = 0
        sommets_non_colories = set(self.graphe.ues)
        
        # Calculer les degrés
        degres = self.graphe.calculer_degres()
        
        # Colorier le sommet de degré maximal avec la couleur 0
        premier_sommet = max(self.graphe.ues, key=lambda ue: degres[ue])
        coloration[premier_sommet] = 0
        sommets_non_colories.remove(premier_sommet)
        
        couleur_courante = 1
        
        while sommets_non_colories:
            # Calculer le degré de saturation pour chaque sommet non colorié
            degres_saturation = {}
            
            for sommet in sommets_non_colories:
                # Ensemble des couleurs utilisées par les voisins coloriés
                couleurs_voisins = set()
                for voisin in self.graphe.liste_adjacence[sommet]:
                    if voisin in coloration:
                        couleurs_voisins.add(coloration[voisin])
                
                degres_saturation[sommet] = len(couleurs_voisins)
            
            # Sélectionner le sommet avec le degré de saturation maximal
            # (et en cas d'égalité, celui avec le degré maximal)
            sommet_a_colorier = max(
                sommets_non_colories,
                key=lambda ue: (degres_saturation[ue], degres[ue])
            )
            
            # Trouver la plus petite couleur disponible
            couleurs_interdites = set()
            for voisin in self.graphe.liste_adjacence[sommet_a_colorier]:
                if voisin in coloration:
                    couleurs_interdites.add(coloration[voisin])
            
            couleur = 0
            while couleur in couleurs_interdites:
                couleur += 1
            
            coloration[sommet_a_colorier] = couleur
            sommets_non_colories.remove(sommet_a_colorier)
        
        self.coloration_dsatur = coloration
        self.nb_couleurs_dsatur = max(coloration.values()) + 1
        self.temps_dsatur = time.time() - debut
        
        return coloration

    def afficher_coloration(self, coloration, nom_algo):
        """
        Affiche la coloration obtenue de manière lisible.
        
        Args:
            coloration (dict): Résultat de la coloration
            nom_algo (str): Nom de l'algorithme utilisé
        """
        print(f"\n=== COLORATION - Algorithme {nom_algo} ===")
        
        # Grouper par couleur
        couleurs = {}
        for ue, couleur in coloration.items():
            if couleur not in couleurs:
                couleurs[couleur] = []
            couleurs[couleur].append(ue)
        
        nb_couleurs = len(couleurs)
        print(f"Nombre de couleurs utilisées: {nb_couleurs}\n")
        
        for couleur in sorted(couleurs.keys()):
            ues = sorted(couleurs[couleur])
            print(f"Couleur {couleur} (Créneau {couleur}): {', '.join(ues)}")

    def comparer_algorithmes(self):
        """
        Compare les performances des deux algorithmes.
        """
        print("\n" + "="*60)
        print("COMPARAISON DES ALGORITHMES DE COLORATION")
        print("="*60)
        
        # Exécuter les deux algorithmes
        self.welsh_powell()
        self.dsatur()
        
        # Afficher les résultats
        self.afficher_coloration(self.coloration_wp, "Welsh-Powell")
        print(f"  Temps d'exécution: {self.temps_wp*1000:.3f} ms")
        
        self.afficher_coloration(self.coloration_dsatur, "DSATUR")
        print(f"  Temps d'exécution: {self.temps_dsatur*1000:.3f} ms")
        
        # Tableau comparatif
        print("\n" + "="*60)
        print("TABLEAU COMPARATIF")
        print("="*60)
        print(f"{'Métrique':<30} {'Welsh-Powell':<20} {'DSATUR':<20}")
        print("-" * 70)
        print(f"{'Nombre de couleurs':<30} {self.nb_couleurs_wp:<20} {self.nb_couleurs_dsatur:<20}")
        print(f"{'Temps (ms)':<30} {self.temps_wp*1000:<20.3f} {self.temps_dsatur*1000:<20.3f}")
        
        # Déterminer le meilleur
        if self.nb_couleurs_wp < self.nb_couleurs_dsatur:
            print(f"\n✓ Welsh-Powell est meilleur (moins de couleurs)")
        elif self.nb_couleurs_dsatur < self.nb_couleurs_wp:
            print(f"\n✓ DSATUR est meilleur (moins de couleurs)")
        else:
            print(f"\n✓ Les deux algorithmes utilisent le même nombre de couleurs")


if __name__ == "__main__":
    print("[PARTIE 2] Coloration de graphe\n")
    
    graphe = GrapheExamens()
    coloration = ColorationGraphe(graphe)
    
    coloration.comparer_algorithmes()
    
    print("\n✓ Module coloration.py testé avec succès")
