import joblib
from features.feature_engineering import create_features

model = joblib.load("models/spam_model.pkl")


def predict_spam(call_data):

    features = create_features(call_data)

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]

    return {"prediction": int(prediction), "spam_probability": float(probability)}


