# Prédiction du défaut de paiement sur carte de crédit

Ce mini-projet de data mining étudie le risque de défaut de paiement le mois suivant. Les notebooks Python serviront à explorer les données, comparer cinq modèles de classification et évaluer une version optimisée du meilleur modèle. La comparaison s’appuiera principalement sur le rappel, le F1 et le ROC-AUC.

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

## Organisation du dépôt

| Dossier | Contenu |
| --- | --- |
| `data/` | Données utilisées dans les notebooks |
| `notebooks/` | Exploration, prétraitement, modélisation et évaluation |
| `src/` | Code Python réutilisable |
| `reports/figures/` | Figures destinées au rapport |
