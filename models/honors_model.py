from sqlalchemy import Boolean,Integer,Column,String,ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class Honors(Base):
    __tablename__ = "honors"

    honorsId = Column(Integer,primary_key=True,autoincrement=True)
    honors_name = Column(String(255),nullable=False)

    # honors_degree_relationship = relationship("Degree",secondary= degree_honors,back_populates="degree_honors_relationship")

    degreeHonors_relationship = relationship("Degree_Honors",back_populates="honors")