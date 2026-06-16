#!/usr/bin/env python3
"""
main.py — Point d'entrée principal du projet
Projet : Planification d'examens par coloration de graphes
L2 Informatique — Université de Yaoundé I
"""

import sys
from planning import PlanningExamens
from coloration import ColorationGraphe
from graphe import GrapheExamens
from affectation import AffectationSalles


def afficher_menu():
    """
    Affiche le menu principal du programme.
    """
    print("\n" + "="*70)
    print("PLANIFICATION D'EXAMENS PAR COLORATION DE GRAPHES")
    print("L2 Informatique — Université de Yaoundé I")
    print("="*70)
    print("\n1. Générer le planning complet (Welsh-Powell)")
    print("2. Générer le planning complet (DSATUR)")
    print("3. Afficher les statistiques du graphe")
    print("4. Comparer les deux algorithmes")
    print("5. Quitter")
    print("\n" + "="*70)


def option_planning_wp():
    """
    Génére le planning avec l'algorithme Welsh-Powell.
    """
    print("\n[Option 1] Génération du planning - Welsh-Powell\n")
    
    planning = PlanningExamens(algo_coloration="welsh_powell")
    planning.generer_planning_complet()
    planning.afficher_planning()
    planning.exporter_csv("planning_welsh_powell.csv")
    planning.afficher_statistiques_finales()
    
    print("\n✓ Planning Welsh-Powell exporté dans: planning_welsh_powell.csv")


def option_planning_dsatur():
    """
    Génére le planning avec l'algorithme DSATUR.
    """
    print("\n[Option 2] Génération du planning - DSATUR\n")
    
    planning = PlanningExamens(algo_coloration="dsatur")
    planning.generer_planning_complet()
    planning.afficher_planning()
    planning.exporter_csv("planning_dsatur.csv")
    planning.afficher_statistiques_finales()
    
    print("\n✓ Planning DSATUR exporté dans: planning_dsatur.csv")


def option_statistiques_graphe():
    """
    Affiche les statistiques du graphe et visualise le graphe.
    """
    print("\n[Option 3] Statistiques du graphe\n")
    
    graphe = GrapheExamens()
    graphe.afficher_matrice_adjacence()
    graphe.afficher_liste_adjacence()
    graphe.afficher_statistiques()
    graphe.visualiser_graphe('graphe_conflicts.png')
    
    print("\n✓ Graphe visualisé et sauvegardé dans: graphe_conflicts.png")


def option_comparaison():
    """
    Compare les deux algorithmes de coloration.
    """
    print("\n[Option 4] Comparaison des algorithmes\n")
    
    graphe = GrapheExamens()
    coloration = ColorationGraphe(graphe)
    coloration.comparer_algorithmes()
    
    print("\n✓ Comparaison terminée")


def main():
    """
    Fonction principale : boucle de menu.
    """
    while True:
        afficher_menu()
        choix = input("Entrez votre choix (1-5): ").strip()
        
        if choix == "1":
            option_planning_wp()
        elif choix == "2":
            option_planning_dsatur()
        elif choix == "3":
            option_statistiques_graphe()
        elif choix == "4":
            option_comparaison()
        elif choix == "5":
            print("\nAu revoir!")
            sys.exit(0)
        else:
            print("\n✗ Choix invalide. Veuillez entrer un nombre entre 1 et 5.")
        
        input("\nAppuyez sur Entrée pour continuer...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgramme interrompu par l'utilisateur.")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Erreur: {e}")
        sys.exit(1)
