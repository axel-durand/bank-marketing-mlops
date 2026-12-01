| Modèle | `standard` (StandardScaler) | `robust` (RobustScaler) | `minmax` (MinMaxScaler) | Meilleur réglage retenu |
| :--- | :---: | :---: | :---: | :--- |
| **logreg** (Régression logistique) | 0.390 | 0.390 | 0.390 | `modele__C=1.0` |
| **hgb** (HistGradientBoosting) | **0.430** | **0.430** | **0.430** | `modele__learning_rate=0.05`, `modele__max_depth=None` |
| **rf** (Random Forest) | 0.417 | 0.417 | 0.417 | `modele__max_depth=None`, `modele__min_samples_leaf=5` |
| **knn** (k plus proches voisins) | 0.337 | 0.317 | 0.351 | `modele__n_neighbors=100` (50 en `robust`) |

