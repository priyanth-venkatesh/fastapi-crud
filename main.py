from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models
from database import SessionLocal, engine
from schemas import UserCreate

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/users/")
def create_user(payload: UserCreate, db: Session = Depends(get_db)):

    db_user = models.User(
        username=payload.username,
        email=payload.email,
        password=payload.password,
        first_name=payload.first_name,
        last_name=payload.last_name,
        phone_number=payload.phone_number
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    db_address = models.UserAddress(
        user_id=db_user.id,
        address_line_1=payload.address.address_line_1,
        address_line_2=payload.address.address_line_2,
        city=payload.address.city,
        state_province=payload.address.state_province,
        zip_code=payload.address.zip_code,
        country=payload.address.country
    )

    db.add(db_address)
    db.commit()

    return {"message": "User + Address added", "user_id": db_user.id}

@app.get("/users/")
def get_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users


@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        return {"error": "User not found"}
    address = db.query(models.UserAddress).filter(models.UserAddress.user_id == user_id).first()
    return {"user": user, "address": address}


@app.put("/users/{user_id}")
def update_user(user_id: int, payload: UserCreate, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        return {"error": "User not found"}

    user.username = payload.username
    user.email = payload.email
    user.password = payload.password
    user.first_name = payload.first_name
    user.last_name = payload.last_name
    user.phone_number = payload.phone_number

    address = db.query(models.UserAddress).filter(models.UserAddress.user_id == user_id).first()
    if address:
        address.address_line_1 = payload.address.address_line_1
        address.address_line_2 = payload.address.address_line_2
        address.city = payload.address.city
        address.state_province = payload.address.state_province
        address.zip_code = payload.address.zip_code
        address.country = payload.address.country

    db.commit()

    return {"message": "User updated successfully"}


@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    address = db.query(models.UserAddress).filter(models.UserAddress.user_id == user_id).first()

    if not user:
        return {"error": "User not found"}

    if address:
        db.delete(address) #child first

    db.delete(user) #parent next
    db.commit()

    return {"message": "User deleted successfully"}
