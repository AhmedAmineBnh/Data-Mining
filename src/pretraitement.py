"""Prétraitements partagés entre les notebooks de modélisation."""
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.model_selection import train_test_split

CIBLE = "DEFAUT"


def charger(chemin="../data/v3_variables.csv"):
    """Lit une version des données et renvoie X (variables) et y (cible)."""
    donnees = pd.read_csv(chemin, index_col="ID")
    return donnees.drop(columns=CIBLE), donnees[CIBLE]


def separer(X, y):
    """Séparation train/test commune à tous les modèles (la même que DMP-27)."""
    return train_test_split(X, y, test_size=0.20, stratify=y, random_state=42)


class LimiteurExtremes(BaseEstimator, TransformerMixin):
    """V2 : ramène les valeurs extrêmes entre le 1er et le 99e centile.

    Les bornes sont apprises dans fit(), donc sur le train seulement.
    Seules les colonnes de montants et de taux sont concernées.
    """

    def __init__(self, bas=0.01, haut=0.99):
        self.bas = bas
        self.haut = haut

    def fit(self, X, y=None):
        self.colonnes_ = [c for c in X.columns if c == "LIMIT_BAL" or "_AMT" in c or c.startswith("TAUX_")]
        self.min_ = X[self.colonnes_].quantile(self.bas)
        self.max_ = X[self.colonnes_].quantile(self.haut)
        return self

    def transform(self, X):
        X = X.astype(float)
        X[self.colonnes_] = X[self.colonnes_].clip(self.min_, self.max_, axis=1)
        return X
