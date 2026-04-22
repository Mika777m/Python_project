import tkinter as tk
from tkinter import ttk, messagebox
 
def pgcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def ppcm(a, b):
    return (a * b) / pgcd(a, b)

def calculer():
    try:    
        a = int(entry_a.get())
        b = int(entry_b.get())

        types = combo_type.get()

        if types == "PGCD":
            res = pgcd(a, b)
        elif types == "PPCM":
            res = ppcm(a, b)
        else:
            messagebox.showwarning("Attention", "Veuillez choisir entre PPCM et PGCD")
            return
        
        aff_res.config(text=f"Résultat: {res}")
    
    except ValueError:
        messagebox.showerror("Erreur")

fenetre = tk.Tk()
fenetre.title("Calcul PPCM et PGCD")
fenetre.geometry("250x250")

tk.Label(fenetre, text="a:").pack(pady=3)

entry_a = tk.Entry(fenetre, width=10)
entry_a.pack(pady=5)

tk.Label(fenetre, text="b:").pack(pady=3)

entry_b = tk.Entry(fenetre, width=10)
entry_b.pack(pady=5)

tk.Label(fenetre, text="Choisi entre PPCM et PGCD: ").pack(pady=3)

combo_type = ttk.Combobox(fenetre, values=["PPCM", "PGCD"], width=5)
combo_type.pack(pady=7)

calcul = tk.Button(fenetre, text="Calculer", command=calculer)
calcul.pack(pady=7)

aff_res = tk.Label(fenetre, text="Résultat: ")
aff_res.pack(pady=10)

fenetre.mainloop()