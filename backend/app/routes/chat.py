from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import pandas as pd
import os
from app.chatbot.data_chat import answer_question
from app.chatbot.llm_chat import generate_llm_answer

router = APIRouter(prefix="/chat", tags=["Chat"])

CLEANED_DATA_DIR = os.path.join("data", "cleaned")

class ChatRequest(BaseModel):
    question: str
    filename: str
    use_llm: bool = False

@router.post("/")
async def chat_with_data(request: ChatRequest):
    file_path = os.path.join(CLEANED_DATA_DIR, request.filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail=f"File '{request.filename}' not found. Please upload a CSV first.")
    
    try:
        df = pd.read_csv(file_path)
        
        if request.use_llm:
            try:
                answer = generate_llm_answer(df, request.question)
                return {"answer": answer, "mode": "LLM"}
            except ValueError as ve:
                raise HTTPException(status_code=400, detail=str(ve))
            except Exception as e:
                # Fallback or specific error
                raise HTTPException(status_code=500, detail=f"LLM Error: {str(e)}")
        else:
            response = answer_question(df, request.question)
            response["mode"] = "Rule-based"
            return response
            
    except HTTPException as he:
        raise he
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing data: {str(e)}")
