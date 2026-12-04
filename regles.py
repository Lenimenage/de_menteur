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


def coups_possibles(precedente: Annonce | None, total_des: int) -> list:
    coups = []
    for quantite in range(1, total_des + 1):
        for valeur in range(1, 7):
            candidate = Annonce(quantite, valeur)
            if precedente is None or candidate.quantite > precedente.quantite or (candidate.quantite == precedente.quantite and candidate.valeur > precedente.valeur):
                coups.append(candidate)
    if precedente is not None:
        coups.append("menteur")
    return coups