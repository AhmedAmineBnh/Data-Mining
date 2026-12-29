# Prédiction du défaut de paiement sur carte de crédit

Ce mini-projet de data mining étudie le risque de défaut de paiement le mois suivant. Les notebooks Python explorent les données, comparent cinq modèles de classification et évaluent une version optimisée du modèle retenu. La comparaison s’appuie principalement sur le rappel, le F1 et le ROC-AUC.

## Données

Le jeu de données UCI contient 30 000 clients d’une banque à Taïwan. Téléchargez et extrayez l’archive, puis placez `default of credit card clients.xls` dans `data/`. [Default of Credit Card Clients (UCI)](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)

## Installation et lancement

Installez Python 3.12, puis clonez le dépôt.

```sh
git clone https://github.com/AhmedAmineBnh/Data-Mining.git
cd Data-Mining
```

### Windows (PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

### macOS et Linux

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyterlab
```

Dans JupyterLab, ouvrez le dossier `notebooks/` pour travailler sur les notebooks du projet.

## Notebooks

Exécutez-les dans l’ordre du tableau. Les versions V0, V1 et V3 des données sont déjà dans `data/`, donc chaque notebook peut aussi être lancé seul. Les notebooks 08 et 09 utilisent les modèles et les scores enregistrés par les notebooks 06 et 07.

| Ordre | Notebook | Contenu |
| --- | --- | --- |
| 1 | `01_cadrage` | Dataset, dictionnaire des variables, objectif et métriques |
| 2 | `02_analyse_descriptive` | Qualité des données et codes incohérents |
| 3 | `02_visualisations` | Distributions, corrélations, taux de défaut, prétraitements proposés |
| 4 | `03_nettoyage` | Doublons, recodage et encodage (V0 et V1) |
| 5 | `05_nouvelles_variables` | Cinq variables de comportement (V3) |
| 6 | `04_pretraitements` | Séparation train/test, comparaison des normalisations et des rééquilibrages |
| 7 | `06_modeles_simples` | Régression logistique, KNN, arbre de décision |
| 8 | `07_modeles_ensemble` | Random Forest, XGBoost, importance des variables |
| 9 | `08_evaluation` | Comparaison des cinq modèles sur le test (v1) |
| 10 | `09_optimisation` | Effet de V0 à V4, réglages, seuil, comparaison v1 et v2 |

## Résultats

Résultats de XGBoost sur le test (5 993 clients, dont 1 326 en défaut) :

| Version | Seuil | Rappel | Précision | F1 | ROC-AUC |
| --- | --- | --- | --- | --- | --- |
| v1 | 0,50 | 0,643 | 0,454 | 0,532 | 0,779 |
| v2 | 0,36 | 0,804 | 0,339 | 0,477 | 0,779 |

La v2 détecte plus de défauts, avec deux fois plus de fausses alertes. Le seuil de la v2 suppose qu’un défaut raté coûte cinq fausses alertes.

**Reproductibilité :** les graines aléatoires sont fixées, mais les scores de XGBoost peuvent varier légèrement d’une machine à l’autre. La courbe de coût étant presque plate autour de son minimum, le seuil de la v2 peut aussi changer (0,36 ou 0,39 lors de nos tests). Les conclusions restent les mêmes.

## Organisation du dépôt

| Dossier | Contenu |
| --- | --- |
| `data/` | Versions V0, V1 et V3 des données, et fichier UCI à télécharger |
| `notebooks/` | Exploration, prétraitement, modélisation et évaluation |
| `src/` | Prétraitement partagé entre les notebooks (`pretraitement.py`) |
| `models/` | Modèles entraînés et réglages de la v2 |
| `reports/` | Tableaux de scores |
| `reports/figures/` | Figures destinées au rapport |
