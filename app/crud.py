from sqlalchemy.orm import Session
from sqlalchemy import func
from . import models

# 1. 某专业必修课列表
def get_required_courses(db: Session, major_name: str):
    return (
        db.query(models.Course)
        .join(models.Program)
        .join(models.Major)
        .filter(models.Major.major_name == major_name, models.Program.is_required == True)
        .all()
    )

# 2. 课程学分、学时信息
def get_course_info(db: Session, course_name: str):
    return db.query(models.Course).filter(models.Course.course_name == course_name).all()

# 3. 某专业总学分要求
def get_total_credits(db: Session, major_name: str):
    result = (
        db.query(models.CreditRequirement.total_credits)
        .join(models.Major)
        .filter(models.Major.major_name == major_name)
        .first()
    )
    return result[0] if result else None

# 4. 开设某课程的所有专业
def get_majors_by_course(db: Session, course_name: str):
    return (
        db.query(models.Major.major_name, models.University.uni_name)
        .join(models.School)
        .join(models.University)
        .join(models.Program)
        .join(models.Course)
        .filter(models.Course.course_name == course_name)
        .distinct()
        .all()
    )

# 5. 某学院下所有专业培养方案概览
def get_school_overview(db: Session, school_name: str):
    majors = (
        db.query(models.Major)
        .join(models.School)
        .filter(models.School.school_name == school_name)
        .all()
    )
    overview = []
    for m in majors:
        req_count = db.query(func.count(models.Program.program_id)).filter(
            models.Program.major_id == m.major_id,
            models.Program.is_required == True
        ).scalar()
        elec_count = db.query(func.count(models.Program.program_id)).filter(
            models.Program.major_id == m.major_id,
            models.Program.is_required == False
        ).scalar()
        cred = db.query(models.CreditRequirement.total_credits).filter(
            models.CreditRequirement.major_id == m.major_id
        ).scalar()
        overview.append({
            "major_name": m.major_name,
            "required_courses": req_count,
            "elective_courses": elec_count,
            "total_credits": cred
        })
    return overview

# 6. 关键词模糊搜索课程
def search_courses(db: Session, keyword: str):
    return db.query(models.Course).filter(models.Course.course_name.ilike(f"%{keyword}%")).all()

# 7. 跨校对比：某专业两校总学分
def compare_credits(db: Session, major_name: str):
    return (
        db.query(models.University.uni_name, models.CreditRequirement.total_credits)
        .join(models.Major)
        .join(models.School)
        .join(models.University)
        .filter(models.Major.major_name == major_name)
        .all()
    )

# 8. 跨校对比：两校某专业共同课程
def common_courses(db: Session, major_name: str):
    q1 = set(
        c.course_id for c in db.query(models.Course.course_id)
        .join(models.Program).join(models.Major).join(models.School)
        .filter(models.Major.major_name == major_name, models.School.uni_id == 1)
        .all()
    )
    q2 = set(
        c.course_id for c in db.query(models.Course.course_id)
        .join(models.Program).join(models.Major).join(models.School)
        .filter(models.Major.major_name == major_name, models.School.uni_id == 2)
        .all()
    )
    common_ids = q1 & q2
    return db.query(models.Course).filter(models.Course.course_id.in_(common_ids)).all()

# 9. 某校独有课程
def unique_courses(db: Session, major_name: str, uni_id: int):
    target = set(
        c.course_id for c in db.query(models.Course.course_id)
        .join(models.Program).join(models.Major).join(models.School)
        .filter(models.Major.major_name == major_name, models.School.uni_id == uni_id)
        .all()
    )
    other = set(
        c.course_id for c in db.query(models.Course.course_id)
        .join(models.Program).join(models.Major).join(models.School)
        .filter(models.Major.major_name == major_name, models.School.uni_id != uni_id)
        .all()
    )
    unique_ids = target - other
    return db.query(models.Course).filter(models.Course.course_id.in_(unique_ids)).all()