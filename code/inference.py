
import os
import json
import joblib
import numpy as np

def model_fn(model_dir):
    """Called once at startup - loads all artifacts."""
    # Load model
    model_path = os.path.join(model_dir, "best_model.pkl")
    model = joblib.load(model_path)
    
    # Load scaler (MUST apply same scaling as training!)
    scaler_path = os.path.join(model_dir, "scaler.joblib")
    scaler = joblib.load(scaler_path)
    
    return {"model": model, "scaler": scaler}

def input_fn(request_body, content_type):
    """Parse incoming JSON request."""
    if content_type == "application/json":
        data = json.loads(request_body)
        
        # Support single dict or list of dicts
        if isinstance(data, dict):
            values = [list(data.values())]
        elif isinstance(data, list):
            values = [list(d.values()) for d in data]
        
        return np.array(values, dtype=np.float32)
    
    raise ValueError(f"Unsupported content type: {content_type}")

def predict_fn(input_data, artifacts):
    """Scale input and predict."""
    scaler = artifacts["scaler"]
    model = artifacts["model"]
    
    # CRITICAL: Transform input using the saved scaler
    X_scaled = scaler.transform(input_data)
    
    # Get probability of churn (class 1)
    predictions = model.predict_proba(X_scaled)[:, 1]
    
    return predictions

def output_fn(prediction, accept="application/json"):
    """Format output."""
    result = {
        "prediction": float(round(prediction[0], 4)),
        "will_churn": bool(prediction[0] > 0.5),
        "confidence": "High" if prediction[0] > 0.7 else "Medium" if prediction[0] > 0.4 else "Low"
    }
    return json.dumps(result)
