<<<<<<< HEAD
from sqlalchemy.orm import Session
import models
import schemas


# Create a user
def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.UserDB(
        name=user.name,
        email=user.email
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


# Get all users
def get_users(db: Session):
    return db.query(models.UserDB).all()


# Get one user
def get_user(db: Session, user_id: int):
    return (
        db.query(models.UserDB)
        .filter(models.UserDB.id == user_id)
        .first()
    )


# Delete a user
def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)

    if user is not None:
        db.delete(user)
        db.commit()

    return user

def update_user(db: Session, user_id: int, user: schemas.UserUpdate):
    db_user = get_user(db, user_id)

    if not db_user:
        return None

    if user.name is not None:
        db_user.name = user.name
    if user.email is not None:
        db_user.email = user.email

    db.commit()
    db.refresh(db_user)
    return db_user
=======
from sqlalchemy.orm import Session
import models
import schemas


# Create a user
def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.UserDB(
        name=user.name,
        email=user.email
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


# Get all users
def get_users(db: Session):
    return db.query(models.UserDB).all()


# Get one user
def get_user(db: Session, user_id: int):
    return (
        db.query(models.UserDB)
        .filter(models.UserDB.id == user_id)
        .first()
    )


# Delete a user
def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)

    if user is not None:
        db.delete(user)
        db.commit()

    return user

def update_user(db: Session, user_id: int, user: schemas.UserUpdate):
    db_user = get_user(db, user_id)

    if not db_user:
        return None

    if user.name is not None:
        db_user.name = user.name
    if user.email is not None:
        db_user.email = user.email

    db.commit()
    db.refresh(db_user)
    return db_user
>>>>>>> 5683f81 (firstpush)
