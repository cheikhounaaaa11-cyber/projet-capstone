from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import pickle, numpy as np, os

app = Flask(__name__)
CORS(app)  # <-- Autorise toutes les origines

# ... ton code existant pour / et /predict


# # from flask import Flask, request, jsonify
# # import pickle
# # import numpy as np
# # import os

# app = Flask(__name__)

# ====================================================
# Chargement des modèles en toute sécurité
# ====================================================

model_path = "models/model.pkl"
scaler_path = "models/scaler.pkl"

if not os.path.exists(model_path) or not os.path.exists(scaler_path):
    raise FileNotFoundError("Les fichiers model.pkl ou scaler.pkl sont introuvables dans /models !")

with open(model_path, "rb") as f:
    model = pickle.load(f)

with open(scaler_path, "rb") as f:
    scaler = pickle.load(f)

# ====================================================
# Colonnes attendues (anglais)
# ====================================================

expected_columns = [
    'price', 'bedrooms', 'bathrooms', 'living_area', 'lot_area', 'floors',
    'waterfront', 'view', 'condition', 'construction_quality', 'sqft_basement',
    'zipcode', 'latitude', 'longitude', 'sqft_living15', 'sqft_lot15',
    'sale_year', 'sale_month', 'house_age', 'renovated'
]

# ====================================================
# Route d'accueil
# ====================================================

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "API opérationnelle. Envoyez une requête POST à /predict"})


# ====================================================
# Route /predict
# ====================================================


@app.route('/test_predict')
def test_predict():
    return send_from_directory('static', 'test_predict.html')



@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Aucune donnée JSON"}), 400

    # vérifier les colonnes manquantes
    missing = [c for c in expected_columns if c not in data]
    if missing:
        return jsonify({"error": f"Colonnes manquantes : {', '.join(missing)}"}), 400

    # préparation des données
    input_values = [data[col] for col in expected_columns]

    # scaling
    scaled = scaler.transform([input_values])

    # prédiction
    pred = model.predict(scaled)[0]

    return jsonify({"prediction": float(pred)})


# ====================================================
# Démarrage local
# ====================================================

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)



# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5000, debug=True)




# from flask import Flask, request, jsonify
# import pickle
# import numpy as np

# # Initialiser l'application Flask
# app = Flask(__name__)

# # Charger le modèle et le scaler préalablement sauvegardés
# with open('models/model.pkl', 'rb') as f:
#     model = pickle.load(f)

# with open('models/scaler.pkl', 'rb') as f:
#     scaler = pickle.load(f)

# # Mapping entre les noms de colonnes en anglais (de la requête Postman) et en français (attendus par ton modèle)
# column_mapping = {
#     'price': 'prix',
#     'bedrooms': 'chambres',
#     'bathrooms': 'salles de bain',
#     'living_area': 'surface habitable',
#     'lot_area': 'surface du terrain',
#     'floors': 'nombre d\'étages',
#     'waterfront': 'en bord de mer (0 = non, 1 = oui)',
#     'view': 'view',
#     'condition': 'condition',
#     'construction_quality': 'qualité de la construction',
#     'sqft_basement': 'sqft_basement',
#     'zipcode': 'code postal',
#     'latitude': 'latitude',
#     'longitude': 'longitude',
#     'sqft_living15': 'sqft_living15',
#     'sqft_lot15': 'sqft_lot15',
#     'sale_year': 'annee_vente',
#     'sale_month': 'mois_vente',
#     'house_age': 'age_maison',
#     'renovated': 'maison_renovee'
# }


# # Route racine pour éviter le 404 sur Render
# @app.route('/', methods=['GET'])
# def home():
#     return jsonify({
#         "message": "API opérationnelle. Envoyez une requête POST à /predict"
#     })

# # Route pour prédiction
# @app.route('/predict', methods=['POST'])
# def predict():
#     data = request.get_json()  # Récupère les données envoyées en JSON

#     # Vérification de la présence de toutes les colonnes attendues (les colonnes en anglais)
#     expected_columns = list(column_mapping.keys())
    
#     missing_columns = [col for col in expected_columns if col not in data]
    
#     if missing_columns:
#         return jsonify({'error': f'Missing columns: {", ".join(missing_columns)}'}), 400

#     # Mapper les colonnes de la requête JSON (en anglais) vers les noms français du modèle
#     input_data = [data[col] for col in expected_columns]
    
#     # Appliquer le scaling sur les données en utilisant le scaler chargé
#     input_data_scaled = scaler.transform([input_data])  # Appliquer le même scaling que pendant l'entraînement

#     # Prédiction
#     prediction = model.predict(input_data_scaled)
#     return jsonify({'prediction': prediction[0]})


# if __name__ == '__main__':
#     app.run(debug=True)
