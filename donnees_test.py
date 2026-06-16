"""
donnees_test.py — Données communes de test pour tous les binômes
Projet : Planification d'examens par coloration de graphes
L2 Informatique — Université de Yaoundé I
"""

# ========== UNITÉS D'ENSEIGNEMENT (UEs) ==========
UES = {
    'UE01': {'nom': 'Mathématiques Discrètes', 'credits': 3},
    'UE02': {'nom': 'Algorithmique', 'credits': 3},
    'UE03': {'nom': 'Programmation C', 'credits': 4},
    'UE04': {'nom': 'Bases de Données', 'credits': 3},
    'UE05': {'nom': 'Théorie des Graphes', 'credits': 3},
    'UE06': {'nom': 'Réseau Informatique', 'credits': 3},
    'UE07': {'nom': 'Système d\'Exploitation', 'credits': 3},
    'UE08': {'nom': 'Web et Internet', 'credits': 2},
}

# ========== ÉTUDIANTS ET LEURS UEs INSCRITES ==========
ETUDIANTS = {
    'ETU001': {'nom': 'Jean Dupont', 'ues': ['UE01', 'UE02', 'UE03', 'UE04']},
    'ETU002': {'nom': 'Marie Martin', 'ues': ['UE01', 'UE02', 'UE05', 'UE06']},
    'ETU003': {'nom': 'Pierre Bernard', 'ues': ['UE02', 'UE03', 'UE04', 'UE07']},
    'ETU004': {'nom': 'Sophie Leclerc', 'ues': ['UE01', 'UE03', 'UE05', 'UE08']},
    'ETU005': {'nom': 'Luc Durand', 'ues': ['UE04', 'UE05', 'UE06', 'UE07']},
    'ETU006': {'nom': 'Claire Lefevre', 'ues': ['UE02', 'UE04', 'UE06', 'UE08']},
    'ETU007': {'nom': 'Marc Petit', 'ues': ['UE01', 'UE02', 'UE07', 'UE08']},
    'ETU008': {'nom': 'Anne Dupuis', 'ues': ['UE03', 'UE05', 'UE06', 'UE07']},
    'ETU009': {'nom': 'Thomas Henri', 'ues': ['UE01', 'UE04', 'UE05', 'UE06']},
    'ETU010': {'nom': 'Isabelle Roux', 'ues': ['UE02', 'UE03', 'UE05', 'UE08']},
}

# ========== SALLES DE CLASSE DISPONIBLES ==========
SALLES = {
    'SALLE01': {'nom': 'Amphithéâtre Principal', 'capacite': 150, 'type': 'standard'},
    'SALLE02': {'nom': 'Salle A101', 'capacite': 50, 'type': 'standard'},
    'SALLE03': {'nom': 'Salle A102', 'capacite': 50, 'type': 'standard'},
    'SALLE04': {'nom': 'Laboratoire Informatique 1', 'capacite': 30, 'type': 'labo'},
    'SALLE05': {'nom': 'Laboratoire Informatique 2', 'capacite': 30, 'type': 'labo'},
    'SALLE06': {'nom': 'Salle B201', 'capacite': 40, 'type': 'standard'},
}

# ========== CRÉNEAUX HORAIRES DISPONIBLES ==========
CRENEAUX = [
    'Lun-09h00-11h00',
    'Lun-13h00-15h00',
    'Lun-15h30-17h30',
    'Mar-09h00-11h00',
    'Mar-13h00-15h00',
    'Mar-15h30-17h30',
    'Mer-09h00-11h00',
    'Mer-13h00-15h00',
    'Mer-15h30-17h30',
    'Jeu-09h00-11h00',
    'Jeu-13h00-15h00',
    'Jeu-15h30-17h30',
    'Ven-09h00-11h00',
    'Ven-13h00-15h00',
]

# ========== NOMBRE D'ÉTUDIANTS PAR UE (pour calcul capacité salle) ==========
EFFECTIFS_UES = {
    'UE01': 8,   # Math Discrètes : 8 étudiants
    'UE02': 7,   # Algorithmique : 7 étudiants
    'UE03': 6,   # Prog C : 6 étudiants
    'UE04': 7,   # BD : 7 étudiants
    'UE05': 7,   # Graphes : 7 étudiants
    'UE06': 6,   # Réseaux : 6 étudiants
    'UE07': 6,   # SE : 6 étudiants
    'UE08': 5,   # Web : 5 étudiants
}
