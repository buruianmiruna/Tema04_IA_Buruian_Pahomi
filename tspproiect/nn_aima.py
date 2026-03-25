"""
Wrapper pentru implementarea NN din biblioteca aima3.
"""

import time
try:
    from aima3.search import nearest_neighbor_tsp
except ImportError:
    print("Eroare: aima3 nu este instalat. Ruleaza: pip install aima3")
    print("Folosind implementarea manuala ca fallback...")
    from nearest_neighbor import rezolva_tsp_nn as nearest_neighbor_tsp

def _convertește_matrice_pentru_aima(matrice):
    """
    Converteste matricea in formatul cerut de aima3 (dictionar de dictionare).
    """
    n = len(matrice)
    distances = {}
    for i in range(n):
        distances[i] = {}
        for j in range(n):
            distances[i][j] = matrice[i][j]
    return distances

def rezolva_tsp_nn_aima(n, matrice, start=0):
    """
    Rezolva TSP folosind nearest_neighbor_tsp din aima3.
    
    Args:
        n: Numarul de orase
        matrice: Matricea de distante
        start: Orasul de start
        
    Returns:
        tuple: (traseu, cost)
    """
    distances = _convertește_matrice_pentru_aima(matrice)
    cities = list(range(n))
    
    # aima3 returneaza doar traseul, trebuie sa calculam costul
    traseu = nearest_neighbor_tsp(start, cities, distances)
    
    # Calculam costul
    cost = 0
    for i in range(len(traseu) - 1):
        cost += matrice[traseu[i]][traseu[i + 1]]
    cost += matrice[traseu[-1]][traseu[0]]  # Intoarcere la start
    
    return traseu, cost

def rezolva_tsp_nn_aima_multistart(n, matrice):
    """
    Ruleaza NN din aima3 din fiecare oras ca punct de start.
    
    Args:
        n: Numarul de orase
        matrice: Matricea de distante
        
    Returns:
        tuple: (best_traseu, best_cost, toate_costurile)
    """
    best_traseu = None
    best_cost = float('inf')
    toate_costurile = []
    
    for start in range(n):
        traseu, cost = rezolva_tsp_nn_aima(n, matrice, start)
        toate_costurile.append(cost)
        
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu
    
    return best_traseu, best_cost, toate_costurile