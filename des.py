import random


def lancer(nb_des: int, rng: random.Random) -> list[int]:
    des = []
    for i in range(nb_des):
        des.append(rng.randint(1, 6))
    return des


def compter(des: list[int], valeur: int) -> int:
    
    compteur = 0
    for d in des:
        if d == valeur:
            compteur += 1
    return compteur

