import pandas as pd
from app.database import engine, SessionLocal
from app.models import Base, University, School, Major, Course, Program, CreditRequirement

Base.metadata.create_all(bind=engine)

def load_data():
    db = SessionLocal()
    uni = pd.read_csv("data/university.csv", header=None,
                      names=["uni_id", "uni_name"])
    sch = pd.read_csv("data/school.csv", header=None,
                      names=["school_id", "school_name", "uni_id"])
    maj = pd.read_csv("data/major.csv", header=None,
                      names=["major_id", "major_name", "school_id", "degree", "duration"])
    cou = pd.read_csv("data/course.csv", header=None,
                      names=["course_id", "course_name", "credit", "hours", "semester"])
    prog = pd.read_csv("data/program.csv", header=None,
                       names=["program_id", "major_id", "course_id", "semester", "course_type", "is_required"])
    cred = pd.read_csv("data/credit_requirement.csv", header=None,
                       names=["req_id", "major_id", "total_credits", "required_credits", "elective_credits", "practice_credits", "year"])

    db.bulk_insert_mappings(University, uni.to_dict(orient="records"))
    db.bulk_insert_mappings(School, sch.to_dict(orient="records"))
    db.bulk_insert_mappings(Major, maj.to_dict(orient="records"))
    db.bulk_insert_mappings(Course, cou.to_dict(orient="records"))
    prog["is_required"] = prog["is_required"].astype(str).str.lower().map({"true": True, "false": False})
    db.bulk_insert_mappings(Program, prog.to_dict(orient="records"))
    db.bulk_insert_mappings(CreditRequirement, cred.to_dict(orient="records"))

    db.commit()
    db.close()
    print("数据导入完成！")

if __name__ == "__main__":
    load_data()