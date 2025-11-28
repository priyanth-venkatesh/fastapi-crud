from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class UserAddress(Base):
    __tablename__ = "user_address"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("user_dtls.id"))
    address_line_1 = Column(String)
    address_line_2 = Column(String)
    city = Column(String)
    state_province = Column(String)
    zip_code = Column(String)
    country = Column(String)

    user = relationship("User", back_populates="address")


class User(Base):
    __tablename__ = "user_dtls"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    first_name = Column(String)
    last_name = Column(String, nullable=True)
    phone_number = Column(String, nullable=True)

    address = relationship("UserAddress", back_populates="user")