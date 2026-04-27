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
        
        aff_res.config(text=f"Résultat :     {res}")
    
    except ValueError:
        messagebox.showerror("Erreur! Veuillez entrez la valeure de A et B")

fenetre = tk.Tk()
fenetre.title("Calcul PPCM et PGCD")
fenetre.geometry("250x250")

tk.Label(fenetre, text="Entrez A:").place(x = 30, y = 0)


entry_a = tk.Entry(fenetre, width=10)
entry_a.place(x = 100, y = 0)

tk.Label(fenetre, text="Entrez B:").place(x = 30, y = 50)

entry_b = tk.Entry(fenetre, width=10)
entry_b.place(x = 100, y = 50)

tk.Label(fenetre, text="Choisir entre PPCM et PGCD: ").place(x = 50, y = 90)

combo_type = ttk.Combobox(fenetre, values=["PPCM", "PGCD"], width=7)
combo_type.place(x = 100, y = 122)

calcul = tk.Button(fenetre, text="Calculer", command=calculer)
calcul.place(x = 100, y = 160)

aff_res = tk.Label(fenetre, text="Résultat :")
aff_res.place(x = 50, y = 200)

fenetre.mainloop()