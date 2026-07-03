from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import crud

app = FastAPI(title="培养方案查询系统")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/majors/{major_name}/required_courses")
def required_courses(major_name: str, db: Session = Depends(get_db)):
    courses = crud.get_required_courses(db, major_name)
    return [{"name": c.course_name, "credit": c.credit, "hours": c.hours} for c in courses]

@app.get("/courses/{course_name}")
def course_info(course_name: str, db: Session = Depends(get_db)):
    courses = crud.get_course_info(db, course_name)
    return [{"name": c.course_name, "credit": c.credit, "hours": c.hours, "semester": c.semester} for c in courses]

@app.get("/majors/{major_name}/total_credits")
def total_credits(major_name: str, db: Session = Depends(get_db)):
    credits = crud.get_total_credits(db, major_name)
    if credits is None:
        return {"error": "专业未找到"}
    return {"major": major_name, "total_credits": credits}

@app.get("/courses/{course_name}/majors")
def majors_by_course(course_name: str, db: Session = Depends(get_db)):
    results = crud.get_majors_by_course(db, course_name)
    return [{"major_name": r.major_name, "university": r.uni_name} for r in results]

@app.get("/schools/{school_name}/overview")
def school_overview(school_name: str, db: Session = Depends(get_db)):
    return crud.get_school_overview(db, school_name)

@app.get("/search/courses")
def search_courses(keyword: str = Query(..., description="课程关键词"), db: Session = Depends(get_db)):
    courses = crud.search_courses(db, keyword)
    return [{"name": c.course_name, "credit": c.credit} for c in courses]

@app.get("/compare/credits")
def compare_credits(major: str = Query(...), db: Session = Depends(get_db)):
    data = crud.compare_credits(db, major)
    return [{"university": d.uni_name, "total_credits": d.total_credits} for d in data]

@app.get("/compare/common_courses")
def common_courses(major: str = Query(...), db: Session = Depends(get_db)):
    courses = crud.common_courses(db, major)
    return [c.course_name for c in courses]

@app.get("/compare/unique_courses")
def unique_courses(major: str = Query(...), uni_id: int = Query(..., description="1=西南财大,2=上海财大"), db: Session = Depends(get_db)):
    courses = crud.unique_courses(db, major, uni_id)
    return [c.course_name for c in courses]

# 自然语言接口
from .nl_query import nl_to_result

@app.post("/nl_query")
def natural_language_query(question: str = Query(...), db: Session = Depends(get_db)):
    return nl_to_result(question, db)