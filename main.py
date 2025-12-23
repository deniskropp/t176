from contextlib import asynccontextmanager
from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import create_db_and_tables, get_db
import crud
import models

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(title="Prompt Library API", lifespan=lifespan)

@app.post("/prompts/", response_model=models.PromptOut)
def create_prompt(prompt: models.PromptCreate, db: Session = Depends(get_db)):
    return crud.create_prompt(db=db, prompt=prompt)

@app.get("/prompts/", response_model=List[models.PromptOut])
def read_prompts(type: Optional[models.PromptType] = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    if type:
        prompts = crud.get_prompts_by_type(db, prompt_type=type, skip=skip, limit=limit)
    else:
        prompts = crud.get_prompts(db, skip=skip, limit=limit)
    return prompts

@app.get("/prompts/{prompt_id}", response_model=models.PromptOut)
def read_prompt(prompt_id: int, db: Session = Depends(get_db)):
    db_prompt = crud.get_prompt(db, prompt_id=prompt_id)
    if db_prompt is None:
        raise HTTPException(status_code=404, detail="Prompt not found")
    return db_prompt

@app.put("/prompts/{prompt_id}", response_model=models.PromptOut)
def update_prompt(prompt_id: int, prompt: models.PromptUpdate, db: Session = Depends(get_db)):
    db_prompt = crud.update_prompt(db, prompt_id=prompt_id, prompt=prompt)
    if db_prompt is None:
        raise HTTPException(status_code=404, detail="Prompt not found")
    return db_prompt

@app.delete("/prompts/{prompt_id}", response_model=models.PromptOut)
def delete_prompt(prompt_id: int, db: Session = Depends(get_db)):
    db_prompt = crud.delete_prompt(db, prompt_id=prompt_id)
    if db_prompt is None:
        raise HTTPException(status_code=404, detail="Prompt not found")
    return db_prompt

@app.get("/")
def read_root():
    return {"message": "Welcome to the Prompt Library API"}