from sqlalchemy import Table, Column, Integer, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from database.database import Base

# degree_honors = Table(
#     "degree_honors",
#     Base.metadata,
#     Column("degreeId",Integer,ForeignKey("Degrees.degreeId"),primary_key=True),
#     Column("honorsId",Integer,ForeignKey("honors.honorsId"),primary_key=True)
# )

class Degree_Honors(Base):
    __tablename__ = "degree_honors"

    degreeId =  Column(Integer,ForeignKey("Degrees.degreeId"),primary_key=True)
    honorsId =  Column(Integer,ForeignKey("honors.honorsId"),primary_key=True)

    degree = relationship("Degrees",back_populates="degreeHonors_relationship")
    honors = relationship("Honors",back_populates="degreeHonors_relationship")