from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from typing import List, Dict
import string
from pydantic import BaseModel
from app.core.auth import get_current_active_user
from app.models.user import User

router = APIRouter()

# Simple in-memory storage for MVP
KNOWLEDGE_BASE = []

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@router.post("/ai_assistant/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, current_user: User = Depends(get_current_active_user)):
    # Remove punctuation for better keyword matching
    user_query = request.message.lower()
    cleaned_query = user_query.translate(str.maketrans('', '', string.punctuation))
    
    relevant_contexts = []
    
    # Very basic search logic
    for doc in KNOWLEDGE_BASE:
        # Check if any significant word from query appears in doc
        # Use cleaned_query split, and lower threshold slightly
        if any(word in doc["content"].lower() for word in cleaned_query.split() if len(word) > 2):
            relevant_contexts.append(f"From {doc['filename']}: {doc['content'][:300]}...") 
            
    context_str = "\n\n".join(relevant_contexts)
    
    if context_str:
        response_text = (
            f"Found relevent info in knowledge base:\n"
            f"{context_str}\n\n"
            f"AI Answer: Based on the materials, I can explain that [Simulated Generation]..."
        )
    else:
        response_text = (
            f"I checked my knowledge base but couldn't find specific documents matching your query. "
            f"I can still help with general questions! (received: '{request.message}')"
        )

    return ChatResponse(response=response_text)

@router.post("/ai_assistant/upload")
async def upload_material(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_active_user)
):
    if not current_user.is_admin:
         raise HTTPException(status_code=403, detail="Not authorized")
    
    content = await file.read()
    try:
        text_content = content.decode("utf-8")
        KNOWLEDGE_BASE.append({"filename": file.filename, "content": text_content})
    except Exception as e:
        raise HTTPException(status_code=400, detail="Invalid file format. Please upload text/markdown.")
        
    return {"message": f"Successfully uploaded {file.filename}", "total_docs": len(KNOWLEDGE_BASE)}

@router.get("/ai_assistant/documents")
def list_documents(current_user: User = Depends(get_current_active_user)):
    if not current_user.is_admin:
         raise HTTPException(status_code=403, detail="Not authorized")
    return [{"filename": doc["filename"], "length": len(doc["content"])} for doc in KNOWLEDGE_BASE]

@router.get("/ai_assistant/status")
def status():
    return {"status": "AI Assistant Plugin Active", "docs_count": len(KNOWLEDGE_BASE)}
