from app.models.sql_models import sql_models
from sqlalchemy.orm import Session
from app import schemas
from typing import List

def get_item(db: Session, item_id: int):
    return db.query(sql_models.Item).filter(sql_models.Item.id == item_id).first()

def get_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(sql_models.Item).offset(skip).limit(limit).all()

def create_item(db: Session, item: schemas.ItemCreate):
    db_item = sql_models.Item(name=item.name, description=item.description)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def bulk_create_items(db: Session, items: List[schemas.ItemCreate]):
    db_items = [sql_models.Item(name=i.name, description=i.description) for i in items]
    db.bulk_save_objects(db_items)
    db.commit()
    return db_items
