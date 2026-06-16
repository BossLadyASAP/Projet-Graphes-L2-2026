# Planification d'Examens par Coloration de Graphes

## 📋 Description

Projet L2 Informatique — Théorie des Graphes | Université de Yaoundé I

Ce projet développe un outil de planification automatique d'examens utilisant la **théorie des graphes** et des **algorithmes de coloration**.

### Concept

- Chaque **Unité d'Enseignement (UE)** est représentée par un **sommet** du graphe
- Une **arête** existe entre deux UE si elles partagent des **étudiants en commun**
- Le problème se réduit à une **coloration de graphe** : chaque couleur représente un **créneau horaire**
- Les salles sont affectées automatiquement selon les **contraintes de capacité**

## 🎯 Objectifs

✓ Générer un planning d'examens valide  
✓ Minimiser le nombre de créneaux nécessaires  
✓ Respecter les contraintes de capacité des salles  
✓ Comparer deux algorithmes de coloration  
✓ Exporter le planning en CSV  

## 📁 Structure du Projet

```
├── donnees_test.py          # Données communes (UEs, étudiants, salles, créneaux)
├── graphe.py                # [PARTIE 1] Construction et visualisation du graphe
├── coloration.py            # [PARTIE 2] Algorithmes Welsh-Powell et DSATUR
├── affectation.py           # [PARTIE 3] Affectation des salles
├── planning.py              # [PARTIE 3] Génération et export du planning
├── main.py                  # Point d'entrée interactif
├── README.md                # Ce fichier
├── .gitignore               # Configuration Git
└── requirements.txt         # Dépendances Python
```

## 🛠️ Installation

### Prérequis

- Python 3.7+
- pip (gestionnaire de paquets Python)

### Installation des dépendances

```bash
pip install -r requirements.txt
```

Ou manuellement :

```bash
pip install networkx matplotlib
```

## 🚀 Utilisation

### Mode Interactif

```bash
python main.py
```

Choisissez parmi les options du menu :

1. Générer le planning (Welsh-Powell)
2. Générer le planning (DSATUR)
3. Afficher les statistiques du graphe
4. Comparer les algorithmes
5. Quitter

### Mode Script

#### Générer le planning complet

```python
from planning import PlanningExamens

planning = PlanningExamens(algo_coloration="welsh_powell")
planning.generer_planning_complet()
planning.afficher_planning()
planning.exporter_csv("planning.csv")
```

#### Analyser le graphe

```python
from graphe import GrapheExamens

graphe = GrapheExamens()
graphe.afficher_statistiques()
graphe.visualiser_graphe("graphe.png")
```

#### Comparer les algorithmes

```python
from coloration import ColorationGraphe
from graphe import GrapheExamens

graphe = GrapheExamens()
coloration = ColorationGraphe(graphe)
coloration.comparer_algorithmes()
```

## 📊 Fichiers de Sortie

- **planning_welsh_powell.csv** — Planning avec Welsh-Powell
- **planning_dsatur.csv** — Planning avec DSATUR
- **graphe_conflicts.png** — Visualisation du graphe de conflits

## 📝 Format du Planning CSV

| UE_Code | UE_Nom | Creneau_Num | Creneau_Horaire | Salle_ID | Salle_Nom | Effectif_Etudiants | Capacite_Salle | Taux_Occupation_% |
|---------|--------|-------------|-----------------|----------|-----------|-------------------|-----------------|------------------|
| UE01 | Math Discrètes | 0 | Lun-09h00-11h00 | SALLE02 | Salle A101 | 8 | 50 | 16.0 |
| UE02 | Algorithmique | 1 | Lun-13h00-15h00 | SALLE03 | Salle A102 | 7 | 50 | 14.0 |

## 🔬 Algorithmes Implémentés

### Welsh-Powell

- Trie les sommets par **degré décroissant**
- Colore chaque sommet avec la **plus petite couleur disponible**
- **Complexité** : O(n²)
- **Avantages** : Simple et rapide
- **Inconvénients** : Peut ne pas être optimal

### DSATUR

- Sélectionne le sommet avec le **degré de saturation maximal**
- Colore avec la **plus petite couleur disponible**
- **Complexité** : O(n³) en pire cas
- **Avantages** : Généralement plus optimal que Welsh-Powell
- **Inconvénients** : Plus lent

## 👥 Répartition des Tâches (Suggestion)

| Binôme | Partie | Fichier | Responsabilités |
|--------|--------|---------|------------------|
| Binôme 1 | 1 | graphe.py | Matrice adjacence, liste adjacence, visualisation |
| Binôme 2 | 2 | coloration.py | Welsh-Powell, optimisations |
| Binôme 3 | 2 | coloration.py | DSATUR, comparaisons |
| Binôme 4 | 3 | affectation.py + planning.py | Affectation salles, export CSV, audit |

## 📚 Prérequis Théoriques

- **Théorie des graphes** : sommets, arêtes, adjacence, degré
- **Coloration de graphe** : nombre chromatique, clique, ensemble indépendant
- **Algorithmes** : triage, structures de données, complexité
- **Concepts Python** : listes, dictionnaires, classes, fichiers

## 🐛 Débogage

Décommentez les lignes suivantes dans les fichiers pour activer les logs de débogage :

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## ✅ Tests

Pour tester un module individuellement :

```bash
python graphe.py          # Test du module graphe
python coloration.py      # Test du module coloration
python planning.py        # Test du module planning
```

## 📞 Support

- **Chef de projet** : Preslie Chanel
- **Référent technique** : Ronel
- **Contact** : [À completer]

## 📄 Licences

Ce projet est sous licence Apache 2.0.

## 🎓 À Propos

**L2 Informatique — Théorie des Graphes**  
**Université de Yaoundé I**  
Année universitaire 2025–2026

---

**Dernier mise à jour** : 16 Juin 2026
