import re
from sqlalchemy.orm import Session
from . import crud
from .models import Course

MAJOR_NAMES = ["金融学", "金融学（证券及期货方向）", "信用管理", "投资学", "保险学"]

def extract_major(text: str) -> str:
    for m in MAJOR_NAMES:
        if m in text:
            return m
    return None

def nl_to_result(question: str, db: Session):
    question = question.strip()
    # 对比总学分
    if ("对比" in question or "比较" in question) and "总学分" in question:
        major = extract_major(question)
        if major:
            data = crud.compare_credits(db, major)
            return [{"学校": d.uni_name, "总学分": d.total_credits} for d in data]
        return {"error": "未识别专业"}
    # 某专业必修课
    if "必修课" in question and ("有哪些" in question or "列表" in question):
        major = extract_major(question)
        if major:
            courses = crud.get_required_courses(db, major)
            return [{"课程": c.course_name, "学分": c.credit} for c in courses]
        return {"error": "未识别专业"}
    # 某专业总学分
    if "总学分" in question and "多少" in question:
        major = extract_major(question)
        if major:
            credits = crud.get_total_credits(db, major)
            return {"专业": major, "总学分": credits}
        return {"error": "未识别专业"}
    # 某课程信息
    if "学分" in question and "学时" in question:
        all_courses = db.query(Course).all()
        for c in all_courses:
            if c.course_name in question:
                return {"课程": c.course_name, "学分": c.credit, "学时": c.hours}
        return {"error": "未识别课程"}
    # 哪些专业开设某课
    if "哪些专业" in question or "什么专业" in question:
        all_courses = db.query(Course).all()
        for c in all_courses:
            if c.course_name in question:
                data = crud.get_majors_by_course(db, c.course_name)
                return [{"专业": d.major_name, "学校": d.uni_name} for d in data]
        return {"error": "未识别课程"}
    # 模糊搜索
    if "搜索" in question or "查找" in question:
        keyword = re.sub(r"搜索|查找|课程", "", question).strip()
        if keyword:
            courses = crud.search_courses(db, keyword)
            return [{"课程": c.course_name, "学分": c.credit} for c in courses]
        return {"error": "未提供关键词"}
    return {"message": "无法理解的问题"}