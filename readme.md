# Analyse de Sentiments avec Python et Transformers

## Description
Ce projet a été créé par **Haytem Salim**.  
Il permet d'analyser automatiquement les commentaires d'un fichier CSV pour déterminer si le sentiment exprimé est **positif**, **négatif** ou **neutre**.  
Le script utilise les modèles pré-entraînés de la librairie **Transformers** pour réaliser l'analyse de sentiments et génère :  
- Un **résumé statistique** dans un fichier `requirements.txt`  
- Un **graphique en camembert** de la répartition des sentiments dans `graphique.png`

---

## Fonctionnalités
- Lecture d’un fichier CSV contenant les commentaires  
- Analyse de sentiment pour chaque commentaire avec un modèle IA pré-entraîné  
- Calcul des statistiques générales (nombre de commentaires positifs, négatifs, neutres)  
- Export du résultat dans un fichier texte `requirements.txt`  
- Sauvegarde d’un graphique de répartition des sentiments dans `graphique.png`  

---

## Installation

Assurez-vous d’avoir Python 3.10 ou supérieur et installez les librairies nécessaires :

```bash
pip install pandas transformers torch matplotlib
Utilisation
Placez votre fichier CSV dans le même dossier que le script et nommez-le commentaires.csv (ou modifiez le nom dans le script).

Lancez le script :

bash
Copier le code
python analyse_sentiments.py
Les résultats seront générés dans :

requirements.txt → Résumé et détails par commentaire

graphique.png → Graphique de répartition des sentiments

Structure du projet
graphql
Copier le code
sentimai_analyzer/
├── analyse_sentiments.py    # Script principal
├── commentaires.csv         # Fichier CSV avec les commentaires
├── requirements.txt         # Résultat texte généré
├── graphique.png            # Graphique généré
└── README.md                # Documentation du projet
Exemple de résultat
📊 Résumé général :
Total de commentaires : 100
Positifs : 50 (50.00%)
Négatifs : 40 (40.00%)
Neutres : 10 (10.00%)

🧠 Détails par commentaire :

commentaire	label	score
J'adore ce produit !	POSITIVE	0.998
Service lent et médiocre	NEGATIVE	0.992
Correct sans plus	NEUTRAL	0.750

Remarques
Assurez-vous que votre fichier CSV contient une colonne nommée commentaire.

Le script peut prendre quelques secondes si le CSV contient beaucoup de commentaires.

Le modèle utilisé est celui par défaut de transformers pour l'analyse de sentiments (distilbert-base-uncased-finetuned-sst-2-english).

Auteur
Haytem Salim – Étudiant ingénieur en développement (EMSI), Casablanca, Maroc.

📧 salimhaytem.11@gmail.com

Licence
Ce projet est libre d’utilisation et modifiable à votre convenance.

yaml
Copier le code

---

Si tu veux, je peux aussi te **faire une version “pro” avec badge, capture du graphique et style plus moderne pour GitHub**.  

Veux‑tu que je fasse ça ?