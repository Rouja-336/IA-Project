import tkinter as tk
from tkinter import messagebox
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Données simples
data = pd.DataFrame({
    'budget': [150, 50, 80, 30, 120],
    'duree': [12, 24, 10, 30, 8],
    'employes': [10, 4, 6, 3, 8],
    'experience': [5, 1, 3, 1, 4],
    'complexite': [3, 5, 2, 4, 2],
    'risque': [0, 1, 0, 1, 0]
})

X = data.drop('risque', axis=1)
Y = data['risque']

model = DecisionTreeClassifier()
model.fit(X, Y)

def diagnostiquer_projet(budget, duree, employes, experience, complexite):
    projet = pd.DataFrame([[budget, duree, employes, experience, complexite]],
        columns=X.columns)
    return "Risque Élevé" if model.predict(projet)[0] == 1 else "Risque Faible"

# Interface
def predict():
    try:
        result = diagnostiquer_projet(
            int(e1.get()), int(e2.get()),
            int(e3.get()), int(e4.get()), int(e5.get())
        )
        messagebox.showinfo("Résultat", result)
    except:
        messagebox.showerror("Erreur", "Entre des nombres valides")

app = tk.Tk()
app.title("Prédiction du Risque")

labels = ["Budget", "Durée", "Employés", "Expérience", "Complexité"]
entries = []

for l in labels:
    tk.Label(app, text=l).pack()
    e = tk.Entry(app)
    e.pack()
    entries.append(e)

e1, e2, e3, e4, e5 = entries

tk.Button(app, text="Prédire", command=predict).pack(pady=10)
app.mainloop()