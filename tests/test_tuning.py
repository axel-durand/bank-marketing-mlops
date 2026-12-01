import pytest

from mlops_projet.models.pipeline import MODELES, build_pipeline
from mlops_projet.models.tuning import GRILLES, rechercher


@pytest.mark.parametrize("model", MODELES)
def test_grille_acceptee_par_le_pipeline(model):
    premiers = {nom: valeurs[0] for nom, valeurs in GRILLES[model].items()}
    build_pipeline(model).set_params(**premiers)


def test_recherche_logreg(jeu):
    X, y = jeu
    recherche = rechercher("logreg", "standard", X, y)
    assert recherche.best_params_["modele__C"] in GRILLES["logreg"]["modele__C"]
