import pandas as pd

def create_features(call_data):

    features = {}

    features["call_frequency"] = call_data.get("call_frequency", 0)
    features["unique_receivers"] = call_data.get("unique_receivers", 0)
    features["spam_reports"] = call_data.get("spam_reports", 0)
    features["avg_call_duration"] = call_data.get("avg_call_duration", 0)

    df = pd.DataFrame([features])

    return df