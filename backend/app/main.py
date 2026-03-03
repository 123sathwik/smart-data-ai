from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from app.routes import upload, chat, sql_chat, ai_query, predict, auto_dashboard, query_dashboard
import logging
import time
import uuid
import json
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

# --- Enterprise Logging Setup ---
if not os.path.exists("logs"):
    os.makedirs("logs")

# Configure logger
logger = logging.getLogger("smartdata")
logger.setLevel(logging.INFO)

# File handler for app.log
file_handler = logging.FileHandler("logs/app.log")
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# --------------------------------

load_dotenv()

app = FastAPI(title="Smart Data AI API")

# --- Observability Middleware ---
class ObservabilityMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        request_id = str(uuid.uuid4())
        
        # Process the request
        response = await call_next(request)
        
        # Calculate execution time
        duration_ms = round((time.time() - start_time) * 1000, 2)
        
        # Add headers for tracking
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Execution-Time-MS"] = str(duration_ms)
        
        # Log the request
        logger.info(
            f"ID: {request_id} | "
            f"Method: {request.method} | "
            f"Path: {request.url.path} | "
            f"Status: {response.status_code} | "
            f"Duration: {duration_ms}ms"
        )
        
        return response

app.add_middleware(ObservabilityMiddleware)
# ----------------------------------

# Enable CORS
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(upload.router)
app.include_router(chat.router)
app.include_router(sql_chat.router)
app.include_router(ai_query.router)
app.include_router(predict.router)
app.include_router(auto_dashboard.router)
app.include_router(query_dashboard.router)

@app.get("/")
async def root():
    return {"message": "Smart Data AI Backend Running"}

@app.get("/health")
async def health():
    return {"status": "OK"}

@app.get("/debug-api-key")
async def debug_api_key():
    if os.getenv("GROQ_API_KEY"):
        return {"api_key_loaded": True}
    else:
        return {"api_key_loaded": False}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))
