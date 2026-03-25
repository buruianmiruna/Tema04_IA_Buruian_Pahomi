"""
Implementare backtracking pentru TSP cu 4 moduri de oprire.
"""

import time
import sys
sys.setrecursionlimit(10**6)

class BacktrackingState:
    """Stare pentru backtracking - folosita pentru a partaja date intre apeluri."""
    def __init__(self, n, matrice, mod, timp_max=None, y_max=None):
        self.n = n
        self.matrice = matrice
        self.mod = mod
        self.timp_max = timp_max
        self.y_max = y_max
        self.timp_start = time.time()
        
        self.cost_minim = float('inf')
        self.traseu_optim = None
        self.nr_solutii = 0
        self.oprire = False

def _backtracking(oras_curent, vizitat, traseu, cost_curent, state):
    """
    Functie recursiva interna pentru backtracking.
    """
    if state.oprire:
        return
    
    # Verificare limita de timp pentru modul 'timp'
    if state.mod == 'timp' and time.time() - state.timp_start >= state.timp_max:
        state.oprire = True
        return
    
    # Am vizitat toate orasele
    if len(traseu) == state.n:
        cost_total = cost_curent + state.matrice[oras_curent][traseu[0]]
        state.nr_solutii += 1
        
        if cost_total < state.cost_minim:
            state.cost_minim = cost_total
            state.traseu_optim = traseu.copy()
        
        # Verificare conditii de oprire
        if state.mod == 'prima':
            state.oprire = True
        elif state.mod == 'y_solutii' and state.nr_solutii >= state.y_max:
            state.oprire = True
        return
    
    # Incercam toate orasele nevizitate
    for urmator in range(state.n):
        if state.oprire:
            return
        if vizitat[urmator]:
            continue
        
        cost_nou = cost_curent + state.matrice[oras_curent][urmator]
        
        # Prunere branch-and-bound pentru modurile care cauta optimul
        if state.mod in ['toate', 'prima', 'y_solutii'] and cost_nou >= state.cost_minim:
            continue
        
        vizitat[urmator] = True
        traseu.append(urmator)
        _backtracking(urmator, vizitat, traseu, cost_nou, state)
        traseu.pop()
        vizitat[urmator] = False

def rezolva_tsp_backtracking(n, matrice, mod='toate', timp_max=None, y_max=None):
    """
    Rezolva TSP folosind backtracking cu mod configurabil de oprire.
    
    Args:
        n: Numarul de orase
        matrice: Matricea de distante
        mod: Modul de oprire ('prima', 'toate', 'timp', 'y_solutii')
        timp_max: Timp maxim in secunde (pentru modul 'timp')
        y_max: Numar maxim de solutii (pentru modul 'y_solutii')
    
    Returns:
        tuple: (traseu_optim, cost_minim, nr_solutii, timp_executie)
    """
    timp_inceput = time.time()
    
    state = BacktrackingState(n, matrice, mod, timp_max, y_max)
    
    vizitat = [False] * n
    vizitat[0] = True  # Pornim din orasul 0
    
    _backtracking(0, vizitat, [0], 0, state)
    
    timp_executie = time.time() - timp_inceput
    
    return state.traseu_optim, state.cost_minim, state.nr_solutii, timp_executie