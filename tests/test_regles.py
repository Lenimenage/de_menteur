from regles import Annonce, annonce_vraie, est_bluff

def test_verite():
    assert annonce_vraie(Annonce(2, 5), [5, 2, 3, 5])
    assert annonce_vraie(Annonce(1, 5), [1, 3, 5, 5])
    assert not annonce_vraie(Annonce(3, 5), [1, 2, 5, 5])


def test_bluff():
    assert est_bluff(Annonce(2, 5), [2, 3])
    assert not est_bluff(Annonce(2, 3), [2, 3])