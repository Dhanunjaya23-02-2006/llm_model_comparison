from config import MODEL_CONFIG

def estimate_cost(model_name,tokens=500):
    return MODEL_CONFIG[model_name]["cost"] * tokens