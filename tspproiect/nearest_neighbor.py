"""
Implementare manuala a euristicii celui mai apropiat vecin (Nearest Neighbor).
"""

import time
import copy

def rezolva_tsp_nn(n, matrice, start=0):
    """
    Varianta de baza NN - construieste un tur pornind din orasul start.
    
    Args:
        n: Numarul de orase
        matrice: Matricea de distante
        start: Orasul de start
        
    Returns:
        tuple: (traseu, cost)
    """
    vizitat = [False] * n
    vizitat[start] = True
    traseu = [start]
    oras_curent = start
    cost_total = 0
    
    # Construim traseul
    for _ in range(n - 1):
        # Gasim cel mai apropiat oras nevizitat
        cel_mai_aproape = -1
        dist_min = float('inf')
        
        for oras in range(n):
            if not vizitat[oras] and matrice[oras_curent][oras] < dist_min:
                dist_min = matrice[oras_curent][oras]
                cel_mai_aproape = oras
        
        # Adaugam orasul in traseu
        cost_total += dist_min
        traseu.append(cel_mai_aproape)
        vizitat[cel_mai_aproape] = True
        oras_curent = cel_mai_aproape
    
    # Intoarcere la start
    cost_total += matrice[oras_curent][start]
    
    return traseu, cost_total

def rezolva_tsp_nn_multistart(n, matrice):
    """
    Ruleaza NN din fiecare oras ca punct de start si returneaza cel mai bun tur.
    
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
        traseu, cost = rezolva_tsp_nn(n, matrice, start)
        toate_costurile.append(cost)
        
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu
    
    return best_traseu, best_cost, toate_costurile

def rezolva_tsp_nn_timp(n, matrice, timp_max):
    """
    Ruleaza NN multistart cat timp permite timpul.
    
    Args:
        n: Numarul de orase
        matrice: Matricea de distante
        timp_max: Timp maxim in secunde
        
    Returns:
        tuple: (best_traseu, best_cost, nr_rulari)
    """
    timp_start = time.time()
    best_traseu = None
    best_cost = float('inf')
    nr_rulari = 0
    
    start = 0
    while time.time() - timp_start < timp_max and start < n:
        traseu, cost = rezolva_tsp_nn(n, matrice, start)
        nr_rulari += 1
        
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu
        
        start += 1
    
    return best_traseu, best_cost, nr_rulari