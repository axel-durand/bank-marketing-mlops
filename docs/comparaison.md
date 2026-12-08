| Modèle | `standard` (StandardScaler) | `robust` (RobustScaler) | `minmax` (MinMaxScaler) | Meilleur réglage retenu |
| :--- | :---: | :---: | :---: | :--- |
| **logreg** (Régression logistique) | 0.390 | 0.390 | 0.390 | `modele__C=1.0` |
| **hgb** (HistGradientBoosting) | **0.430** | **0.430** | **0.430** | `modele__learning_rate=0.05`, `modele__max_depth=None` |
| **rf** (Random Forest) | 0.417 | 0.417 | 0.417 | `modele__max_depth=None`, `modele__min_samples_leaf=5` |
| **knn** (k plus proches voisins) | 0.337 | 0.317 | 0.351 | `modele__n_neighbors=100` (50 en `robust`) |
## Partie 3 : choix du modèle

| Modèle | cv_pr_auc | cout_val |
|--------|-----------|----------|
| hgb    | 0.430     | 28 460 € |
| rf     | 0.417     | 29 675 € |
| logreg | 0.390     | 32 160 € |
| knn    | 0.337     | 32 370 € |

### 1. Quel modèle choisissez-vous, et pourquoi ?

**hgb** : c'est la campagne la moins chère en validation,
et il a aussi la meilleure PR AUC. En bonus, il est plus rapide que rf.

### 2. Pourquoi choisir sur cout_val et pas sur cout_test ?

La validation sert à choisir, le test à annoncer. Si on choisit sur le test, on garde le
modèle qui a eu de la chance sur ces clients, et le coût annoncé devient trop optimiste.
