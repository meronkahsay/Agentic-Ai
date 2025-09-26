
# import os
# from fastapi import FastAPI
# import uvicorn
# from google.adk.cli.fast_api import get_fast_api_app

# AGENT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "multi_tool_agent")
# SESSION_SERVICE_URI = "sqlite:///./sessions.db"
# ALLOWED_ORIGINS = ["*"]
# SERVE_WEB_INTERFACE = True

# app: FastAPI = get_fast_api_app(
#     agents_dir=AGENT_DIR,
#     session_service_uri=SESSION_SERVICE_URI,
#     allow_origins=ALLOWED_ORIGINS,
#     web=SERVE_WEB_INTERFACE,
# )

# if __name__ == "__main__":
   
#     uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))



# main.py
import os
from google.adk.cli.fast_api import get_fast_api_app
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any, Dict

app = FastAPI()

class AgentRequest(BaseModel):
    input: Dict[str, Any]

@app.get("/agents")
def list_agents():
    return ["WarHealthPredictor"]

@app.post("/agents/WarHealthPredictor/run")
def run_agent(payload: AgentRequest):
    try:
        region = payload.input.get("region", "Unknown")
        context = payload.input.get("context", "")
        
        # Import here to avoid circular imports
        from predictor import predict_health_risks
        
        result = predict_health_risks(region, context)
        return result
    except Exception as e:
        print(f"ERROR: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
