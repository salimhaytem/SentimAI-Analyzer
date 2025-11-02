# Installer les librairies nécessaires (une seule fois)
# pip install pandas transformers torch matplotlib

import pandas as pd
from transformers import pipeline
import matplotlib.pyplot as plt
import os

# === 1️⃣ Vérifier et charger le fichier CSV ===
csv_file = "commentaires.csv"
if not os.path.exists(csv_file):
    raise FileNotFoundError(f"Le fichier {csv_file} n'existe pas dans ce dossier !")

data = pd.read_csv(csv_file)

# === 2️⃣ Charger le modèle de sentiment ===
sentiment_analyzer = pipeline("sentiment-analysis")

# === 3️⃣ Appliquer le modèle à chaque commentaire ===
labels = []
scores = []

for commentaire in data['commentaire']:
    result = sentiment_analyzer(str(commentaire))[0]
    labels.append(result['label'])
    scores.append(result['score'])

data['label'] = labels
data['score'] = scores

# === 4️⃣ Calcul des statistiques ===
total = len(data)
positif = (data['label'] == 'POSITIVE').sum()
negatif = (data['label'] == 'NEGATIVE').sum()
neutral = (data['label'] == 'NEUTRAL').sum() if 'NEUTRAL' in data['label'].unique() else 0

pourcentage_pos = (positif / total) * 100
pourcentage_neg = (negatif / total) * 100
pourcentage_neu = (neutral / total) * 100

# === 5️⃣ Écrire le résultat dans un fichier ===
output_file = "requirements.txt"
with open(output_file, "w", encoding="utf-8") as f:
    f.write("📊 Résumé général :\n")
    f.write(f"Total de commentaires : {total}\n")
    f.write(f"Positifs : {positif} ({pourcentage_pos:.2f}%)\n")
    f.write(f"Négatifs : {negatif} ({pourcentage_neg:.2f}%)\n")
    if neutral > 0:
        f.write(f"Neutres : {neutral} ({pourcentage_neu:.2f}%)\n")
    f.write("\n🧠 Détails par commentaire :\n")
    f.write(data[['commentaire', 'label', 'score']].to_string(index=False))

print(f"✅ Résultat écrit dans {output_file}")

# === 6️⃣ Sauvegarder le graphique en image ===
plt.pie(
    [pourcentage_pos, pourcentage_neg, pourcentage_neu],
    labels=["Positifs", "Négatifs", "Neutres"],
    autopct='%1.1f%%',
    colors=["#4ade80", "#f87171", "#facc15"]
)
plt.title("Répartition des sentiments")
plt.savefig("graphique.png")  # sauvegarde en PNG
plt.close()  # ferme le graphique pour ne pas l'afficher
print("✅ Graphique sauvegardé sous graphique.png")
