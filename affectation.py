"""
affectation.py — Affectation des salles aux examens
Partie 3 : Gestion des salles et capacités
Projet : Planification d'examens par coloration de graphes
"""

from donnees_test import SALLES, EFFECTIFS_UES


class AffectationSalles:
    """
    Classe pour affecter les salles aux UEs en fonction de leur capacité et type.
    """

    def __init__(self, coloration, type_algo="welsh_powell"):
        """
        Initialise le module d'affectation des salles.
        
        Args:
            coloration (dict): Dictionnaire {UE: couleur (créneau)}
            type_algo (str): Type d'algorithme utilisé
        """
        self.coloration = coloration
        self.type_algo = type_algo
        self.affectations = {}  # {(UE, créneau): salle}
        self.salles_occupees = {}  # {créneau: {salle: UE}}
        self.audit_rapport = []

    def affecter_salles(self):
        """
        Affecte les salles aux UEs en respectant les contraintes de capacité.
        
        Retour:
            dict: Dictionnaire {UE: salle}
        """
        # Initialiser les créneaux
        nb_creneaux = max(self.coloration.values()) + 1
        for i in range(nb_creneaux):
            self.salles_occupees[i] = {}
        
        affectations_ue = {}  # {UE: salle}
        
        # Grouper les UEs par créneau
        ues_par_creneau = {}
        for ue, creneau in self.coloration.items():
            if creneau not in ues_par_creneau:
                ues_par_creneau[creneau] = []
            ues_par_creneau[creneau].append(ue)
        
        # Affecter les salles pour chaque créneau
        for creneau in sorted(ues_par_creneau.keys()):
            ues = sorted(ues_par_creneau[creneau], key=lambda ue: EFFECTIFS_UES.get(ue, 0), reverse=True)
            
            for ue in ues:
                effectif = EFFECTIFS_UES.get(ue, 0)
                salle_assignee = self._trouver_meilleure_salle(creneau, effectif)
                
                if salle_assignee:
                    affectations_ue[ue] = salle_assignee
                    self.salles_occupees[creneau][salle_assignee] = ue
                    self.audit_rapport.append(
                        f"✓ {ue} (effectif: {effectif}) → {salle_assignee} ({SALLES[salle_assignee]['nom']}, cap: {SALLES[salle_assignee]['capacite']})"
                    )
                else:
                    self.audit_rapport.append(
                        f"✗ ERREUR: Impossible d'affecter une salle à {ue} (effectif: {effectif}) au créneau {creneau}"
                    )
        
        self.affectations = affectations_ue
        return affectations_ue

    def _trouver_meilleure_salle(self, creneau, effectif):
        """
        Trouve la meilleure salle disponible pour un créneau et un effectif donnés.
        Priorité : salle avec capacité minimale suffisante.
        
        Args:
            creneau (int): Numéro du créneau
            effectif (int): Nombre d'étudiants
            
        Retour:
            str: ID de la salle, ou None si aucune n'est disponible
        """
        meilleures_salles = []
        
        for salle_id, salle_data in SALLES.items():
            # Vérifier que la salle est disponible au créneau
            if salle_id not in self.salles_occupees[creneau] and salle_data['capacite'] >= effectif:
                meilleures_salles.append((salle_id, salle_data['capacite']))
        
        if meilleures_salles:
            # Retourner la salle avec la plus petite capacité suffisante
            return min(meilleures_salles, key=lambda x: x[1])[0]
        
        return None

    def afficher_affectations(self):
        """
        Affiche les affectations des salles.
        """
        print("\n=== AFFECTATION DES SALLES ===")
        print(f"Algorithme utilisé: {self.type_algo}\n")
        
        for ue in sorted(self.affectations.keys()):
            salle_id = self.affectations[ue]
            salle_data = SALLES[salle_id]
            creneau = self.coloration[ue]
            effectif = EFFECTIFS_UES.get(ue, 0)
            
            print(f"UE: {ue}")
            print(f"  - Créneau: {creneau}")
            print(f"  - Salle: {salle_id} ({salle_data['nom']})")
            print(f"  - Capacité: {salle_data['capacite']} | Effectif: {effectif}")
            print()

    def generer_audit(self):
        """
        Génère un rapport d'audit détaillé.
        
        Retour:
            list: Liste des messages d'audit
        """
        return self.audit_rapport

    def afficher_audit(self):
        """
        Affiche le rapport d'audit.
        """
        print("\n=== RAPPORT D'AUDIT ===")
        for message in self.audit_rapport:
            print(message)
        
        # Résumé
        nb_reussis = sum(1 for msg in self.audit_rapport if msg.startswith('✓'))
        nb_erreurs = sum(1 for msg in self.audit_rapport if msg.startswith('✗'))
        
        print(f"\nRésumé: {nb_reussis} affectations réussies, {nb_erreurs} erreur(s)")

    def utilisation_salles(self):
        """
        Affiche le taux d'utilisation des salles.
        """
        print("\n=== UTILISATION DES SALLES ===")
        
        total_capacite = sum(salle['capacite'] for salle in SALLES.values())
        total_effectif = sum(EFFECTIFS_UES.values())
        
        print(f"Capacité totale: {total_capacite} places")
        print(f"Effectif total: {total_effectif} étudiants")
        print(f"Taux d'utilisation: {total_effectif/total_capacite*100:.1f}%\n")
        
        for salle_id, salle_data in SALLES.items():
            nb_utilisations = sum(1 for ue_salle in self.affectations.values() if ue_salle == salle_id)
            print(f"{salle_id} ({salle_data['nom']}): utilisée {nb_utilisations} fois")


if __name__ == "__main__":
    print("[PARTIE 3] Affectation des salles\n")
    print("Ce module est utilisé par planning.py")
