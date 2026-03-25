"""
Module pentru experimente de performanta si generare grafice.
"""

import time
import random
import matplotlib.pyplot as plt
from io_utils import genereaza_matrice_aleatorie
from backtracking import rezolva_tsp_backtracking
from nearest_neighbor import rezolva_tsp_nn, rezolva_tsp_nn_multistart, rezolva_tsp_nn_timp

def masoara_timp_bt(n, matrice, mod='prima', **kwargs):
    """
    Masoara timpul de executie pentru backtracking.
    """
    timp_start = time.perf_counter()
    _, _, _, timp = rezolva_tsp_backtracking(n, matrice, mod, **kwargs)
    return timp

def masoara_timp_nn(n, matrice, multistart=False):
    """
    Masoara timpul de executie pentru NN.
    """
    timp_start = time.perf_counter()
    if multistart:
        rezolva_tsp_nn_multistart(n, matrice)
    else:
        rezolva_tsp_nn(n, matrice)
    return time.perf_counter() - timp_start

def ruleaza_experiment():
    """
    Ruleaza experimentul comparativ si genereaza graficele de performanta.
    """
    # Configuratie experiment
    valori_n_bt = [5, 8, 10, 12]
    valori_n_nn = [5, 8, 10, 12, 15, 20, 30, 50]
    seed = 42
    
    print("Ruleaza experimentul de performanta...")
    
    # Colectam datele
    timpi_bt_prima = []
    timpi_bt_y = []
    timpi_nn_simplu = []
    timpi_nn_multistart = []
    
    # Testam NN pentru toate valorile
    for n in valori_n_nn:
        matrice = genereaza_matrice_aleatorie(n, seed)
        
        print(f"Testare NN pentru n={n}...")
        timpi_nn_simplu.append(masoara_timp_nn(n, matrice, multistart=False))
        timpi_nn_multistart.append(masoara_timp_nn(n, matrice, multistart=True))
        
        # BT doar pentru valori mici
        if n in valori_n_bt:
            print(f"Testare BT pentru n={n}...")
            timpi_bt_prima.append(masoara_timp_bt(n, matrice, mod='prima'))
            timpi_bt_y.append(masoara_timp_bt(n, matrice, mod='y_solutii', y_max=n))
    
    # Genereaza graficul 1 - Timp de rulare
    genereaza_grafic_timpi(
        valori_n_bt, valori_n_nn,
        timpi_bt_prima, timpi_bt_y,
        timpi_nn_simplu, timpi_nn_multistart
    )
    
    # Pentru graficul de gap, avem nevoie de solutiile optime
    if len(valori_n_bt) > 0:
        genereaza_grafic_gap(valori_n_bt, seed)
    
    print("Experiment finalizat! Grafice salvate in directorul curent.")

def genereaza_grafic_timpi(n_bt, n_nn, timpi_bt_p, timpi_bt_y, timpi_nn_s, timpi_nn_m):
    """
    Genereaza graficul comparativ al timpilor de executie.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Subplot 1: Scala liniara pentru N mic
    ax1.plot(n_bt, timpi_bt_p, 'bo-', label='BT (prima solutie)', markersize=8)
    ax1.plot(n_bt, timpi_bt_y, 'ro-', label='BT (Y=N solutii)', markersize=8)
    ax1.plot(n_bt, timpi_nn_s[:len(n_bt)], 'gs-', label='NN (simplu)', markersize=8)
    ax1.plot(n_bt, timpi_nn_m[:len(n_bt)], 'ms-', label='NN (multistart)', markersize=8)
    
    ax1.set_xlabel('Numar orase (N)')
    ax1.set_ylabel('Timp executie (secunde)')
    ax1.set_title('Comparare timpi - Scala liniara')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Subplot 2: Scala logaritmica pentru toate valorile NN
    ax2.semilogy(n_nn, timpi_nn_s, 'gs-', label='NN (simplu)', markersize=8)
    ax2.semilogy(n_nn, timpi_nn_m, 'ms-', label='NN (multistart)', markersize=8)
    
    ax2.set_xlabel('Numar orase (N)')
    ax2.set_ylabel('Timp executie (secunde) - scara log')
    ax2.set_title('Scalabilitate NN - Scala logaritmica')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('comparare_performanta.png', dpi=150)
    plt.show()

def genereaza_grafic_gap(valori_n, seed):
    """
    Genereaza graficul cu gap-ul fata de optim pentru NN.
    """
    gaps = []
    
    for n in valori_n:
        matrice = genereaza_matrice_aleatorie(n, seed)
        
        # Obtinem solutia optima (backtracking exhaustiv)
        traseu_opt, cost_opt, _, _ = rezolva_tsp_backtracking(n, matrice, mod='toate')
        
        # Obtinem cea mai buna solutie NN (multistart)
        _, cost_nn, _ = rezolva_tsp_nn_multistart(n, matrice)
        
        # Calculam gap-ul
        gap = ((cost_nn - cost_opt) / cost_opt) * 100
        gaps.append(gap)
        
        print(f"N={n}: cost_opt={cost_opt}, cost_nn={cost_nn}, gap={gap:.2f}%")
    
    # Generam graficul
    plt.figure(figsize=(10, 6))
    plt.bar(range(len(valori_n)), gaps, tick_label=valori_n)
    plt.xlabel('Numar orase (N)')
    plt.ylabel('Gap fata de optim (%)')
    plt.title('Performance Gap: Nearest Neighbor vs Solutia Optima')
    plt.grid(True, alpha=0.3, axis='y')
    
    # Adaugam valoarea exacta deasupra fiecarei bare
    for i, gap in enumerate(gaps):
        plt.text(i, gap + 1, f'{gap:.1f}%', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('gap_performanta.png', dpi=150)
    plt.show()

def genereaza_grafic_calitate_timp_fix():
    """
    Genereaza graficul comparativ calitate vs timp fix (N=20).
    """
    n = 20
    timpi_limitati = [1, 2, 5]  # minute
    matrice = genereaza_matrice_aleatorie(n, seed=42)
    
    costuri_bt = []
    costuri_nn = []
    
    print(f"\nTestare calitate pentru timp fix (N={n}):")
    
    for timp_min in timpi_limitati:
        timp_sec = timp_min * 60
        
        # BT cu limita de timp
        traseu_bt, cost_bt, _, _ = rezolva_tsp_backtracking(
            n, matrice, mod='timp', timp_max=timp_sec
        )
        costuri_bt.append(cost_bt)
        
        # NN cu timp limitat
        _, cost_nn, nr_rulari = rezolva_tsp_nn_timp(n, matrice, timp_sec)
        costuri_nn.append(cost_nn)
        
        print(f"Timp={timp_min}min: BT={cost_bt}, NN={cost_nn} ({nr_rulari} rulari)")
    
    # Generam graficul
    plt.figure(figsize=(10, 6))
    x = range(len(timpi_limitati))
    width = 0.35
    
    plt.bar([i - width/2 for i in x], costuri_bt, width, label='Backtracking (timp limitat)', color='blue', alpha=0.7)
    plt.bar([i + width/2 for i in x], costuri_nn, width, label='Nearest Neighbor (multistart)', color='green', alpha=0.7)
    
    plt.xlabel('Timp limita (minute)')
    plt.ylabel('Cost solutie')
    plt.title(f'Comparare calitate pentru timp fix - N={n}')
    plt.xticks(x, [f'{t} min' for t in timpi_limitati])
    plt.legend()
    plt.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('calitate_timp_fix.png', dpi=150)
    plt.show()

if __name__ == "__main__":
    ruleaza_experiment()
    genereaza_grafic_calitate_timp_fix()