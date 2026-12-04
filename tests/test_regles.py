from regles import Annonce, annonce_vraie, est_bluff, coups_possibles

def test_verite():
    assert annonce_vraie(Annonce(2, 5), [5, 2, 3, 5])
    assert annonce_vraie(Annonce(1, 5), [1, 3, 5, 5])
    assert not annonce_vraie(Annonce(3, 5), [1, 2, 5, 5])


def test_bluff():
    assert est_bluff(Annonce(2, 5), [2, 3])
    assert not est_bluff(Annonce(2, 3), [2, 3])


def test_debut():
    coups = coups_possibles(None, 4)
    assert "menteur" not in coups
    assert len(coups) == 24


def test_surenchere():
    coups = coups_possibles(Annonce(2, 3), 4)
    assert Annonce(2, 4) in coups and Annonce(3, 1) in coups
    assert Annonce(2, 3) not in coups and Annonce(1, 6) not in coups
    assert "menteur" in coups


def test_annonce_maximale():
    assert coups_possibles (Annonce(4, 6), 4) == ["menteur"]