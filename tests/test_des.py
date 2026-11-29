import random
from des import lancer, compter

def test_lancer():
    resultat = lancer(100, random.Random(1))
    assert len(resultat) == 100
    assert all(1 <= d <= 6 for d in resultat)
    assert set(resultat) == {1, 2, 3, 4, 5, 6}

def test_compter():
    assert compter([5, 2, 5, 3, 1], 5) == 2
    assert compter([1, 2], 6) == 0