from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from .database import Base

class University(Base):
    __tablename__ = "university"
    uni_id = Column(Integer, primary_key=True)
    uni_name = Column(String)

class School(Base):
    __tablename__ = "school"
    school_id = Column(Integer, primary_key=True)
    school_name = Column(String)
    uni_id = Column(Integer, ForeignKey("university.uni_id"))

class Major(Base):
    __tablename__ = "major"
    major_id = Column(Integer, primary_key=True)
    major_name = Column(String)
    school_id = Column(Integer, ForeignKey("school.school_id"))
    degree = Column(String)
    duration = Column(Integer)

class Course(Base):
    __tablename__ = "course"
    course_id = Column(Integer, primary_key=True)
    course_name = Column(String)
    credit = Column(Float)
    hours = Column(Integer)
    semester = Column(Integer)

class Program(Base):
    __tablename__ = "program"
    program_id = Column(Integer, primary_key=True)
    major_id = Column(Integer, ForeignKey("major.major_id"))
    course_id = Column(Integer, ForeignKey("course.course_id"))
    semester = Column(Integer)
    course_type = Column(String)
    is_required = Column(Boolean)

class CreditRequirement(Base):
    __tablename__ = "credit_requirement"
    req_id = Column(Integer, primary_key=True)
    major_id = Column(Integer, ForeignKey("major.major_id"))
    total_credits = Column(Float)
    required_credits = Column(Float)
    elective_credits = Column(Float)
    practice_credits = Column(Float)
    year = Column(Integer)