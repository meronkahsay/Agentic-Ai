# predictor.py
import json
from multi_tool_agent.tools import retrieve_context, predict_health_risk

def predict_health_risks(region: str, context: str = "") -> dict:
    # Build query
    query = f"Health risks in {region} due to conflict"
    if context:
        query += f": {context}"
    
    # Retrieve context
    contexts_str = retrieve_context(query, region=region)
    contexts = json.loads(contexts_str)
    
    # Combine context
    full_context = "\n".join([ctx["content"] for ctx in contexts])
    
    # Predict risk
    result_str = predict_health_risk(full_context, f"Predict health risks in {region}")
    result = json.loads(result_str)
    
  
    return {
        "title": f"{region} Health Risk Forecast",
        "description": result.get("reason", "Post-conflict health risks"),
        "disease_risks": [
            {"name": d, "risk": 75, "level": "high"} 
            for d in result.get("diseases", ["Unknown"])
        ],
        "region_name": region,
        "country_name": region,
        "high_risk_flag": True,
        "recommendations": [
            {"title": rec, "description": rec, "priority": "high"}
            for rec in result.get("recommendations", ["Deploy emergency teams"])
        ]
    }