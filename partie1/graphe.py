"""
graphe.py — Partie 1 : Modélisation et visualisation du graphe de conflits d'examens
Binôme 1 | Projet Coloration de Graphes | L2 Informatique — Université de Yaoundé I
Année universitaire 2025–2026
"""

import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from données_test import UES, ETUDIANTS, SALLES


# ==============================================================================
# 1. CONSTRUCTION DE LA MATRICE D'ADJACENCE
# ==============================================================================

def construire_matrice_adjacence(ues: list[str], etudiants: dict) -> list[list[int]]:
    """
    Construit la matrice d'adjacence du graphe de conflits.

    Deux UEs sont en conflit (arête entre elles) si au moins un étudiant
    est inscrit à ces deux UEs simultanément.

    Paramètres :
        ues      -- liste des noms d'UE (les sommets du graphe)
        etudiants -- dictionnaire {étudiant: [liste des UEs suivies]}

    Retourne :
        matrice -- liste de listes (n×n) d'entiers (0 ou 1)
    """
    n = len(ues)
    index = {ue: i for i, ue in enumerate(ues)}
    matrice = [[0] * n for _ in range(n)]

    for cours_etudiant in etudiants.values():
        # Pour chaque paire d'UEs suivies par le même étudiant → conflit
        for i in range(len(cours_etudiant)):
            for j in range(i + 1, len(cours_etudiant)):
                ue_a = cours_etudiant[i]
                ue_b = cours_etudiant[j]
                if ue_a in index and ue_b in index:
                    ia, ib = index[ue_a], index[ue_b]
                    matrice[ia][ib] = 1
                    matrice[ib][ia] = 1

    return matrice


def afficher_matrice(ues: list[str], matrice: list[list[int]]) -> None:
    """
    Affiche la matrice d'adjacence dans le terminal de façon lisible.

    Paramètres :
        ues     -- liste des noms d'UE
        matrice -- matrice d'adjacence (liste de listes)
    """
    largeur = max(len(ue) for ue in ues) + 2
    # En-tête des colonnes
    print(" " * largeur + "  ".join(f"{ue:>{largeur}}" for ue in ues))
    for i, ue in enumerate(ues):
        ligne = f"{ue:>{largeur}}"
        for val in matrice[i]:
            ligne += f"{'':>{largeur}}{val}"
        print(ligne)
    print()


# ==============================================================================
# 2. CONSTRUCTION DE LA LISTE D'ADJACENCE
# ==============================================================================

def construire_liste_adjacence(ues: list[str], matrice: list[list[int]]) -> dict:
    """
    Construit la liste d'adjacence à partir de la matrice d'adjacence.

    Paramètres :
        ues     -- liste des noms d'UE
        matrice -- matrice d'adjacence (liste de listes)

    Retourne :
        liste_adj -- dictionnaire {UE: [liste des UEs voisines]}
    """
    liste_adj = {ue: [] for ue in ues}
    n = len(ues)
    for i in range(n):
        for j in range(n):
            if matrice[i][j] == 1:
                liste_adj[ues[i]].append(ues[j])
    return liste_adj


def afficher_liste_adjacence(liste_adj: dict) -> None:
    """
    Affiche la liste d'adjacence dans le terminal.

    Paramètres :
        liste_adj -- dictionnaire {UE: [liste des voisins]}
    """
    print("=== Liste d'adjacence ===")
    for ue, voisins in liste_adj.items():
        print(f"  {ue} : {', '.join(voisins) if voisins else '(aucun voisin)'}")
    print()


# ==============================================================================
# 3. CALCUL DES DEGRÉS ET STATISTIQUES
# ==============================================================================

def calculer_degres(liste_adj: dict) -> dict:
    """
    Calcule le degré de chaque sommet (nombre de voisins).

    Paramètres :
        liste_adj -- dictionnaire {UE: [liste des voisins]}

    Retourne :
        degres -- dictionnaire {UE: degré (int)}
    """
    return {ue: len(voisins) for ue, voisins in liste_adj.items()}


def afficher_statistiques(ues: list[str], matrice: list[list[int]], degres: dict) -> None:
    """
    Affiche les statistiques du graphe : nombre de sommets, d'arêtes, degrés.

    Paramètres :
        ues     -- liste des noms d'UE
        matrice -- matrice d'adjacence (liste de listes)
        degres  -- dictionnaire {UE: degré}
    """
    n = len(ues)
    nb_aretes = sum(degres.values()) // 2

    print("=== Statistiques du graphe ===")
    print(f"  Nombre de sommets (UEs) : {n}")
    print(f"  Nombre d'arêtes (conflits) : {nb_aretes}")
    print(f"  Degré minimum : {min(degres.values())}")
    print(f"  Degré maximum : {max(degres.values())}")
    print(f"  Degré moyen   : {sum(degres.values()) / n:.2f}")
    print()
    print("  Degrés par UE :")
    for ue, deg in sorted(degres.items(), key=lambda x: -x[1]):
        print(f"    {ue} : {deg}")
    print()


# ==============================================================================
# 4. CONSTRUCTION DU GRAPHE NetworkX
# ==============================================================================

def construire_graphe_nx(ues: list[str], liste_adj: dict) -> nx.Graph:
    """
    Construit un objet graphe NetworkX à partir de la liste d'adjacence.

    Paramètres :
        ues       -- liste des noms d'UE
        liste_adj -- dictionnaire {UE: [liste des voisins]}

    Retourne :
        G -- objet nx.Graph
    """
    G = nx.Graph()
    G.add_nodes_from(ues)
    for ue, voisins in liste_adj.items():
        for voisin in voisins:
            if not G.has_edge(ue, voisin):
                G.add_edge(ue, voisin)
    return G


# ==============================================================================
# 5. VISUALISATION ET EXPORT PNG
# ==============================================================================

def visualiser_graphe(G: nx.Graph, coloration: dict = None,
                      titre: str = "Graphe de conflits d'examens",
                      fichier_sortie: str = "graphe_conflits.png") -> None:
    """
    Visualise le graphe et l'exporte en image PNG.

    Si une coloration est fournie, les sommets sont colorés selon leurs
    créneaux attribués. Sinon, tous les sommets sont bleus.

    Paramètres :
        G             -- objet nx.Graph (graphe de conflits)
        coloration    -- dictionnaire {UE: numéro_couleur} (optionnel)
        titre         -- titre affiché sur le graphe
        fichier_sortie -- chemin du fichier PNG de sortie
    """
    plt.figure(figsize=(14, 9))
    plt.title(titre, fontsize=16, fontweight='bold', pad=20)

    # Disposition des nœuds (spring layout pour lisibilité)
    pos = nx.spring_layout(G, seed=42, k=1.5)

    # Palette de couleurs pour les créneaux
    palette = [
        "#E74C3C", "#3498DB", "#2ECC71", "#F39C12",
        "#9B59B6", "#1ABC9C", "#E67E22", "#2980B9",
        "#27AE60", "#8E44AD", "#F1C40F", "#16A085"
    ]

    if coloration:
        # Couleur par créneau attribué
        couleurs_noeuds = [palette[coloration[ue] % len(palette)] for ue in G.nodes()]
        nb_couleurs = max(coloration.values()) + 1
        legende = [
            mpatches.Patch(color=palette[c % len(palette)], label=f"Créneau {c + 1}")
            for c in range(nb_couleurs)
        ]
        plt.legend(handles=legende, loc='upper left', fontsize=10,
                   title="Créneaux horaires", title_fontsize=11)
    else:
        couleurs_noeuds = ["#3498DB"] * len(G.nodes())

    # Dessin du graphe
    nx.draw_networkx_nodes(G, pos, node_color=couleurs_noeuds,
                           node_size=1800, alpha=0.95)
    nx.draw_networkx_labels(G, pos, font_size=9, font_weight='bold', font_color='white')
    nx.draw_networkx_edges(G, pos, edge_color='#555555', width=1.5, alpha=0.7)

    # Annotation du degré sous chaque nœud
    degres = dict(G.degree())
    pos_labels = {nœud: (x, y - 0.12) for nœud, (x, y) in pos.items()}
    labels_deg = {ue: f"deg={degres[ue]}" for ue in G.nodes()}
    nx.draw_networkx_labels(G, pos_labels, labels=labels_deg,
                            font_size=7, font_color='#333333')

    plt.axis('off')
    plt.tight_layout()
    plt.savefig(fichier_sortie, dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f"[OK] Graphe exporté : {fichier_sortie}")


# ==============================================================================
# 6. PROGRAMME PRINCIPAL
# ==============================================================================

def main():
    """Point d'entrée principal — exécuté lors de l'appel direct du script."""

    print("=" * 60)
    print("  PARTIE 1 — MODÉLISATION DU GRAPHE DE CONFLITS")
    print("  Binôme 1 | Projet Coloration de Graphes | L2 Info")
    print("=" * 60)
    print()

    ues = list(UES)

    # --- Étape 1 : Matrice d'adjacence ---
    print("--- Étape 1 : Construction de la matrice d'adjacence ---\n")
    matrice = construire_matrice_adjacence(ues, ETUDIANTS)
    afficher_matrice(ues, matrice)

    # --- Étape 2 : Liste d'adjacence ---
    print("--- Étape 2 : Construction de la liste d'adjacence ---\n")
    liste_adj = construire_liste_adjacence(ues, matrice)
    afficher_liste_adjacence(liste_adj)

    # --- Étape 3 : Degrés et statistiques ---
    print("--- Étape 3 : Calcul des degrés et statistiques ---\n")
    degres = calculer_degres(liste_adj)
    afficher_statistiques(ues, matrice, degres)

    # --- Étape 4 : Visualisation et export PNG ---
    print("--- Étape 4 : Visualisation du graphe ---\n")
    G = construire_graphe_nx(ues, liste_adj)
    visualiser_graphe(
        G,
        coloration=None,
        titre="Graphe de conflits d'examens (sans coloration)",
        fichier_sortie="graphe_conflits.png"
    )

    print()
    print("[Terminé] graphe.py exécuté avec succès.")
    print("Fichier généré : graphe_conflits.png")
    print()
    print("Données retournées pour les autres binômes :")
    print("  - matrice_adjacence (list[list[int]])")
    print("  - liste_adjacence   (dict)")
    print("  - graphe_nx         (nx.Graph)")
    print()

    # Retourne les structures pour import par les autres parties
    return {
        "ues": ues,
        "matrice_adjacence": matrice,
        "liste_adjacence": liste_adj,
        "degres": degres,
        "graphe_nx": G,
    }


if __name__ == "__main__":
    main()
