# Détection de fraude par carte bancaire
1. Prérequis

Python 3.10+
pip
créer un environnement virtuel :
les commande utilisees:

python -m venv venv
venv\Scripts\activate      pour moi c est sur Windows


 # Cloner le projet
 # Cloner le projet
 git clone https://github.com/cheikhounaaaa11-cyber/projet-capstone.git
 cd mon_projet_api


# Installer les dépendances
pip install -r requirements.txt

# Lancer l’API
flask run
on accede a l API :  http://localhost:5000

# 2. Construire et exécuter le Docker localement

docker build -t mon-api .
docker run -p 5000:5000 mon-api : API disponible sur 
http://localhost:5000

# 3. Rôle des fichiers principaux

Dockerfile :
Décrit comment créer l’image Docker.

Installe Python, copie le projet, installe requirements.

Lance l’application Flask (python app/main.py ou flask run).

requirements.txt:
Contient toutes les dépendances Python (Flask, etc.).

Utilisé à la fois en local et dans Docker.


├── mon_projet_api/
├── app.py        # Fichier principal où l’app Flask est créée
├── models/        # Modèles / gestion des données
│   └── model        # Modele save
├── .dockerignore/            
├── .env               # Variables secrètes (clé API, DB…)
├── requirements.txt   # Dépendances Python
├── Dockerfile         # Instructions Docker
└── README.md          # Documentation du projet

# 5. Version en ligne
https://mon-api-viwp.onrender.com


# 6. (Optionnel) Problèmes rencontrés
Port 5000 bloqué,  changé dans main.py

Module Flask non détecté, problème de virtualenv corrigé

Erreur Docker sur les chemins,  ajustement du WORKDIR
=======
# projet-capstone
projet fin de session  
>>>>>>> 83959056daf2efd9c39c55fe505bd0b32bc0285d
