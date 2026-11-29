from typing import NamedTuple

from des import compter


class Annonce(NamedTuple):
    quantite: int
    valeur: int


def annonce_vraie(annonce: Annonce, tous_les_des: list[int]) -> bool:
    nombre = compter(tous_les_des, annonce.valeur)
    return nombre >= annonce.quantite


def est_bluff(annonce: Annonce, mes_des: list[int]) -> bool:
    nombre = compter(mes_des, annonce.valeur)
    return nombre == 0