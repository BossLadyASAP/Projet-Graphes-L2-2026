"""
planning.py — Génération et export du planning final
Partie 3 : Planification complète
Projet : Planification d'examens par coloration de graphes
"""

import csv
from datetime import datetime
from graphe import GrapheExamens
from coloration import ColorationGraphe
from affectation import AffectationSalles
from donnees_test import CRENEAUX, UES, EFFECTIFS_UES, SALLES


class PlanningExamens:
    """
    Classe maître pour générer le planning complet des examens.
    Orchestre la coloration du graphe et l'affectation des salles.
    """

    def __init__(self, algo_coloration="welsh_powell"):
        """
        Initialise le module de planification.
        
        Args:
            algo_coloration (str): "welsh_powell" ou "dsatur"
        """
        self.algo_coloration = algo_coloration
        self.graphe = None
        self.coloration = None
        self.affectation = None
        self.planning = None

    def generer_planning_complet(self):
        """
        Génère le planning complet en orchestrant tous les modules.
        
        Retour:
            dict: Planning complet {UE: {créneau, salle, nom_ue}}
        """
        print("\n" + "="*70)
        print("GÉNÉRATION DU PLANNING COMPLET DES EXAMENS")
        print("="*70)
        
        # Étape 1 : Construire le graphe
        print("\n[Étape 1] Construction du graphe de conflits...")
        self.graphe = GrapheExamens()
        print(f"  ✓ Graphe construit: {self.graphe.n} sommets, {self.graphe.graphe_nx.number_of_edges()} arêtes")
        
        # Étape 2 : Colorier le graphe
        print(f"\n[Étape 2] Coloration du graphe avec {self.algo_coloration.upper()}...")
        coloration_module = ColorationGraphe(self.graphe)
        
        if self.algo_coloration == "welsh_powell":
            self.coloration = coloration_module.welsh_powell()
            nb_creneaux = coloration_module.nb_couleurs_wp
        else:  # dsatur
            self.coloration = coloration_module.dsatur()
            nb_creneaux = coloration_module.nb_couleurs_dsatur
        
        print(f"  ✓ Coloration terminée: {nb_creneaux} créneaux nécessaires")
        
        # Étape 3 : Affecter les salles
        print(f"\n[Étape 3] Affectation des salles...")
        self.affectation = AffectationSalles(self.coloration, self.algo_coloration)
        self.affectation.affecter_salles()
        print(f"  ✓ {len(self.affectation.affectations)} UEs affectées à des salles")
        
        # Construire le planning final
        self.planning = {}
        for ue, creneau in self.coloration.items():
            salle = self.affectation.affectations.get(ue, "Non assignée")
            self.planning[ue] = {
                "ue_code": ue,
                "ue_nom": UES[ue]['nom'],
                "creneau_num": creneau,
                "creneau_horaire": CRENEAUX[creneau] if creneau < len(CRENEAUX) else "Créneau indéfini",
                "salle_id": salle,
                "salle_nom": SALLES[salle]['nom'] if salle != "Non assignée" else "N/A",
                "effectif": EFFECTIFS_UES.get(ue, 0),
                "capacite_salle": SALLES[salle]['capacite'] if salle != "Non assignée" else 0,
            }
        
        print("\n" + "="*70)
        print("✓ PLANNING COMPLÈTEMENT GÉNÉRÉ")
        print("="*70)
        
        return self.planning

    def afficher_planning(self):
        """
        Affiche le planning de manière lisible.
        """
        if not self.planning:
            print("Erreur: Aucun planning généré. Appelez generer_planning_complet() d'abord.")
            return
        
        print("\n=== PLANNING DES EXAMENS ===")
        print(f"Algorithme: {self.algo_coloration.upper()}\n")
        
        # Trier par créneau
        planning_par_creneau = {}
        for ue, details in self.planning.items():
            creneau = details['creneau_num']
            if creneau not in planning_par_creneau:
                planning_par_creneau[creneau] = []
            planning_par_creneau[creneau].append(details)
        
        for creneau in sorted(planning_par_creneau.keys()):
            créneau_horaire = planning_par_creneau[creneau][0]['creneau_horaire']
            print(f"\n--- CRÉNEAU {creneau} : {créneau_horaire} ---")
            
            for details in sorted(planning_par_creneau[creneau], key=lambda x: x['ue_code']):
                print(f"  {details['ue_code']}: {details['ue_nom']}")
                print(f"    → Salle: {details['salle_id']} ({details['salle_nom']})")
                print(f"    → Effectif: {details['effectif']} étudiants | Capacité: {details['capacite_salle']}")

    def exporter_csv(self, nom_fichier="planning_examens.csv"):
        """
        Exporte le planning en fichier CSV.
        
        Args:
            nom_fichier (str): Nom du fichier CSV de sortie
        """
        if not self.planning:
            print("Erreur: Aucun planning généré.")
            return
        
        try:
            with open(nom_fichier, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = [
                    'UE_Code',
                    'UE_Nom',
                    'Creneau_Num',
                    'Creneau_Horaire',
                    'Salle_ID',
                    'Salle_Nom',
                    'Effectif_Etudiants',
                    'Capacite_Salle',
                    'Taux_Occupation_%'
                ]
                
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for ue, details in sorted(self.planning.items()):
                    taux_occupation = 0
                    if details['capacite_salle'] > 0:
                        taux_occupation = (details['effectif'] / details['capacite_salle']) * 100
                    
                    writer.writerow({
                        'UE_Code': details['ue_code'],
                        'UE_Nom': details['ue_nom'],
                        'Creneau_Num': details['creneau_num'],
                        'Creneau_Horaire': details['creneau_horaire'],
                        'Salle_ID': details['salle_id'],
                        'Salle_Nom': details['salle_nom'],
                        'Effectif_Etudiants': details['effectif'],
                        'Capacite_Salle': details['capacite_salle'],
                        'Taux_Occupation_%': f"{taux_occupation:.1f}"
                    })
            
            print(f"\n✓ Planning exporté dans: {nom_fichier}")
        except Exception as e:
            print(f"✗ Erreur lors de l'export CSV: {e}")

    def afficher_statistiques_finales(self):
        """
        Affiche les statistiques finales du planning.
        """
        if not self.planning:
            print("Erreur: Aucun planning généré.")
            return
        
        print("\n=== STATISTIQUES FINALES ===")
        
        nb_ues = len(self.planning)
        nb_creneaux = max(details['creneau_num'] for details in self.planning.values()) + 1
        nb_salles_utilisees = len(set(details['salle_id'] for details in self.planning.values()))
        total_effectif = sum(details['effectif'] for details in self.planning.values())
        
        print(f"Nombre d'UEs: {nb_ues}")
        print(f"Nombre de créneaux utilisés: {nb_creneaux}")
        print(f"Nombre de salles utilisées: {nb_salles_utilisees}")
        print(f"Total effectif: {total_effectif} étudiants")
        
        # Calcul du taux d'occupation moyen
        taux_total = 0
        for details in self.planning.values():
            if details['capacite_salle'] > 0:
                taux_total += (details['effectif'] / details['capacite_salle']) * 100
        
        taux_moyen = taux_total / nb_ues if nb_ues > 0 else 0
        print(f"Taux d'occupation moyen des salles: {taux_moyen:.1f}%")
        
        print(f"\nAlgorithme utilisé: {self.algo_coloration.upper()}")
        print(f"Date de génération: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")


if __name__ == "__main__":
    print("\n╔═══════════════════════════════════════════════════════════════╗")
    print("║   PROJET: Planification d'examens par coloration de graphes   ║")
    print("║   L2 Informatique — Université de Yaoundé I                  ║")
    print("╚═══════════════════════════════════════════════════════════════╝")
    
    # Générer le planning avec Welsh-Powell
    planning_wp = PlanningExamens(algo_coloration="welsh_powell")
    planning_wp.generer_planning_complet()
    planning_wp.afficher_planning()
    planning_wp.exporter_csv("planning_welsh_powell.csv")
    planning_wp.afficher_statistiques_finales()
    
    print("\n" + "="*70)
    
    # Générer le planning avec DSATUR
    planning_ds = PlanningExamens(algo_coloration="dsatur")
    planning_ds.generer_planning_complet()
    planning_ds.exporter_csv("planning_dsatur.csv")
    
    print("\n✓ Module planning.py exécuté avec succès")
