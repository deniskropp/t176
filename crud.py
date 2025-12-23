from sqlalchemy.orm import Session
import models

def get_prompt(db: Session, prompt_id: int):
    return db.query(models.Prompt).filter(models.Prompt.id == prompt_id).first()

def get_prompts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Prompt).offset(skip).limit(limit).all()

def get_prompts_by_type(db: Session, prompt_type: models.PromptType, skip: int = 0, limit: int = 100):
    return db.query(models.Prompt).filter(models.Prompt.type == prompt_type).offset(skip).limit(limit).all()

def create_prompt(db: Session, prompt: models.PromptCreate):
    db_prompt = models.Prompt(content=prompt.content, type=prompt.type)
    db.add(db_prompt)
    db.commit()
    db.refresh(db_prompt)
    return db_prompt

def update_prompt(db: Session, prompt_id: int, prompt: models.PromptUpdate):
    db_prompt = get_prompt(db, prompt_id)
    if db_prompt:
        update_data = prompt.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_prompt, key, value)
        db.commit()
        db.refresh(db_prompt)
    return db_prompt

def delete_prompt(db: Session, prompt_id: int):
    db_prompt = get_prompt(db, prompt_id)
    if db_prompt:
        db.delete(db_prompt)
        db.commit()
    return db_prompt
