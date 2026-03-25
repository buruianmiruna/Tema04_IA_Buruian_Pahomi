"""
Utilitare pentru operatii I/O si generare matrice.
"""

import random

def citeste_matrice(cale_fisier):
    """
    Citeste matricea de distante dintr-un fisier.
    
    Args:
        cale_fisier: Calea catre fisierul cu matricea
        
    Returns:
        tuple: (n, matrice) unde n este numarul de orase
        
    Format fisier:
        N
        D[0][0] D[0][1] ... D[0][N-1]
        D[1][0] D[1][1] ... D[1][N-1]
        ...
        D[N-1][0] D[N-1][1] ... D[N-1][N-1]
    """
    with open(cale_fisier, 'r') as f:
        n = int(f.readline().strip())
        matrice = []
        for _ in range(n):
            linie = list(map(int, f.readline().strip().split()))
            matrice.append(linie)
    return n, matrice

def genereaza_matrice_aleatorie(n, seed=None):
    """
    Genereaza o matrice de distante simetrica cu valori aleatorii intre 1 si 100.
    
    Args:
        n: Numarul de orase
        seed: Seed pentru reproducibilitate
        
    Returns:
        list: Matricea generata
    """
    if seed is not None:
        random.seed(seed)
    
    matrice = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            val = random.randint(1, 100)
            matrice[i][j] = val
            matrice[j][i] = val
    return matrice