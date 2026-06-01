# Projet de Coloration de Graphes (L2 Informatique)

## Description du Projet
Ce projet, s'inscrivant dans le cadre du cours de Théorie des Graphes en L2 Informatique, a pour objectif la **planification d'examens par coloration de graphes**.

Le service de suivi des programmes d'un établissement a besoin d'un outil pour organiser les examens de fin de période. La période peut être organisée en trimestre ou en semestre. Une période est constituée d'un ensemble de jours dans lesquels se déroule les examens. Chaque jour est constitué de quartes créneaux horaires dans lesquelles peuvent être affectés les examens. Plusieurs cours (appelés Unités d'Enseignement, UE) doivent être planifiés sur des créneaux horaires et dans des salles, sans qu'il y ait de conflits entre eux.

La mission est d'utiliser la théorie des graphes, plus précisément l'algorithme de coloration de graphe, pour résoudre automatiquement ce problème de planification avec le langage Python.

## Structure du Dépôt
Le dépôt sera organisé comme suit :

```
.gitignore
README.md
donnes_test.py
partie1/
  # Fichiers relatifs à la Partie 1
partie2/
  # Fichiers relatifs à la Partie 2
partie3/
  # Fichiers relatifs à la Partie 3
```

## Conventions de Branches
- `main` : Branche principale, contenant uniquement du code stable et fonctionnel.
- `partie1` : Branche dédiée au développement de la première partie du projet (Construction du graphe de conflits).
- `partie2` : Branche dédiée au développement de la deuxième partie du projet (Algorithmes de coloration).
- `partie3` : Branche dédiée au développement de la troisième partie du projet (Affectation des salles et planning final).

## Conventions de Commits
Les messages de commit devront suivre le format suivant pour une meilleure lisibilité et traçabilité :

- `[PartieX] Description du commit` : Pour les commits liés au développement d'une partie spécifique du projet (ex: `[Partie1] Ajout matrice adjacence`).
- `[Fix] Description du commit` : Pour les corrections de bugs (ex: `[Fix] Correction bug DSATUR`).
- `[Feat] Description du commit` : Pour l'ajout de nouvelles fonctionnalités.
- `[Docs] Description du commit` : Pour les mises à jour de la documentation.
- `[Chore] Description du commit` : Pour les tâches de maintenance ou d'organisation du code.


Le fichier `donnees_test.py` à la racine du projet contiendra les données communes de test pour l'ensemble du projet.
