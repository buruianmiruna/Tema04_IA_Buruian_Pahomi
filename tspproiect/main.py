"""
Punctul principal de intrare pentru program.
"""

import argparse
import sys
from io_utils import citeste_matrice
from backtracking import rezolva_tsp_backtracking
from nearest_neighbor import rezolva_tsp_nn, rezolva_tsp_nn_multistart, rezolva_tsp_nn_timp
from nn_aima import rezolva_tsp_nn_aima, rezolva_tsp_nn_aima_multistart

def formateaza_traseu(traseu):
    """Formateaza un traseu pentru afisare."""
    if not traseu:
        return "N/A"
    return " -> ".join(str(oras) for oras in traseu) + f" -> {traseu[0]}"

def main():
    parser = argparse.ArgumentParser(description='Rezolvarea TSP folosind diversi algoritmi')
    
    parser.add_argument('fisier', help='Calea catre fisierul cu matricea de distante')
    parser.add_argument('--algoritm', choices=['bt', 'nn', 'nn_aima'], default='bt',
                       help='Algoritmul de rezolvare (bt, nn, nn_aima)')
    parser.add_argument('--mod', choices=['prima', 'toate', 'timp', 'y_solutii'], default='toate',
                       help='Modul de oprire pentru backtracking')
    parser.add_argument('--timp', type=float, help='Timp maxim in secunde (pentru modul timp)')
    parser.add_argument('--y', type=int, help='Numar maxim de solutii (pentru modul y_solutii)')
    parser.add_argument('--start', type=int, default=0, help='Orasul de start pentru NN simplu')
    
    args = parser.parse_args()
    
    # Citim matricea
    try:
        n, matrice = citeste_matrice(args.fisier)
        print(f"\nProblema TSP cu {n} orase\n")
    except Exception as e:
        print(f"Eroare la citirea fisierului: {e}")
        sys.exit(1)
    
    # Alegem algoritmul
    if args.algoritm == 'bt':
        print(f"Ruleaza backtracking (mod: {args.mod})...")
        traseu, cost, nr_sol, timp = rezolva_tsp_backtracking(
            n, matrice, args.mod, args.timp, args.y
        )
        
        print(f"\nRezultate Backtracking:")
        print(f"Traseu: {formateaza_traseu(traseu)}")
        print(f"Cost:   {cost}")
        print(f"Solutii gasite: {nr_sol}")
        print(f"Timp executie:  {timp:.6f} secunde")
        
    elif args.algoritm == 'nn':
        if args.mod == 'prima' or args.mod == 'toate':
            # Varianta simpla
            print(f"Ruleaza Nearest Neighbor (start={args.start})...")
            traseu, cost = rezolva_tsp_nn(n, matrice, args.start)
            print(f"\nRezultate Nearest Neighbor (start={args.start}):")
            print(f"Traseu: {formateaza_traseu(traseu)}")
            print(f"Cost:   {cost}")
            
        elif args.mod == 'y_solutii':
            # Multistart
            print(f"Ruleaza Nearest Neighbor Multistart...")
            traseu, cost, toate_costurile = rezolva_tsp_nn_multistart(n, matrice)
            print(f"\nRezultate Nearest Neighbor Multistart:")
            print(f"Traseu optim: {formateaza_traseu(traseu)}")
            print(f"Cost optim:   {cost}")
            print("\nCosturi pentru fiecare start:")
            for i, c in enumerate(toate_costurile):
                print(f"  Start {i}: {c}")
                
        elif args.mod == 'timp':
            if not args.timp:
                print("Eroare: Pentru modul 'timp' trebuie specificat --timp")
                sys.exit(1)
            print(f"Ruleaza Nearest Neighbor cu limita de {args.timp} secunde...")
            traseu, cost, nr_rulari = rezolva_tsp_nn_timp(n, matrice, args.timp)
            print(f"\nRezultate Nearest Neighbor (timp limita):")
            print(f"Traseu: {formateaza_traseu(traseu)}")
            print(f"Cost:   {cost}")
            print(f"Rulari efectuate: {nr_rulari}")
            
    else:  # nn_aima
        if args.mod == 'prima' or args.mod == 'toate':
            print(f"Ruleaza Nearest Neighbor (aima3) start={args.start}...")
            traseu, cost = rezolva_tsp_nn_aima(n, matrice, args.start)
            print(f"\nRezultate Nearest Neighbor (aima3):")
            print(f"Traseu: {formateaza_traseu(traseu)}")
            print(f"Cost:   {cost}")
            
        elif args.mod == 'y_solutii':
            print(f"Ruleaza Nearest Neighbor Multistart (aima3)...")
            traseu, cost, toate_costurile = rezolva_tsp_nn_aima_multistart(n, matrice)
            print(f"\nRezultate Nearest Neighbor Multistart (aima3):")
            print(f"Traseu optim: {formateaza_traseu(traseu)}")
            print(f"Cost optim:   {cost}")
            print("\nCosturi pentru fiecare start:")
            for i, c in enumerate(toate_costurile):
                print(f"  Start {i}: {c}")

if __name__ == "__main__":
    main()