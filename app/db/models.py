"""
Database models for users, stores, and mappings
"""
from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from app.db.config import Base

# Association table for many-to-many relationship
user_store_mapping = Table(
    'user_store_mapping',
    Base.metadata,
    Column('user_id', Integer, ForeignKey('users.id')),
    Column('store_id', Integer, ForeignKey('stores.id'))
)

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, nullable=False)  # "HeadOffice" or "StoreOwner"
    
    # Relationship to stores
    stores = relationship("Store", secondary=user_store_mapping, back_populates="users")

class Store(Base):
    __tablename__ = "stores"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    region = Column(String)
    
    # Relationship to users
    users = relationship("User", secondary=user_store_mapping, back_populates="stores")


