import os
import secrets
import uvicorn
from fastapi.staticfiles import StaticFiles
from datetime import datetime, timedelta
from src.lms.api import app
from src.lms.database import init_db, SessionLocal
from src.lms.models import User, RoleEnum, Task, SessionSchedule, get_egypt_now
from src.lms.auth import hash_password

STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")

# Mount Static Web UI
if os.path.exists(STATIC_DIR):
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")

def seed_initial_database():
    """Seeds sample users, tasks, and sessions into SQLite DB if ADMIN-01 is not present."""
    init_db()
    db = SessionLocal()
    try:
        # Check if database already contains users
        any_user = db.query(User).first()
        if not any_user:
            print("Seeding initial sample LMS database...")
            
            demo_admin_password = os.environ.get("CODEGUARD_DEMO_PASSWORD") or secrets.token_urlsafe(24)
            # Users
            admin = User(
                id="ADMIN-01",
                name="Demo Administrator",
                email="admin@example.org",
                role=RoleEnum.ADMIN,
                password_hash=hash_password(demo_admin_password),
                must_change_password=True
            )
            instructor = User(
                id="INST-01",
                name="Demo Instructor",
                email="instructor@example.org",
                role=RoleEnum.INSTRUCTOR,
                password_hash=hash_password(secrets.token_urlsafe(24)),
                must_change_password=True
            )
            sup1 = User(
                id="SUP-01",
                name="Demo Support One",
                email="sup1@example.org",
                role=RoleEnum.SUPPORTER,
                password_hash=hash_password(secrets.token_urlsafe(24)),
                must_change_password=True
            )
            sup2 = User(
                id="SUP-02",
                name="Demo Support Two",
                email="sup2@example.org",
                role=RoleEnum.SUPPORTER,
                password_hash=hash_password(secrets.token_urlsafe(24)),
                must_change_password=True
            )
            hr1 = User(
                id="HR-01",
                name="Demo Coordinator",
                email="hr1@example.org",

                role=RoleEnum.HR,
                password_hash=hash_password(secrets.token_urlsafe(24)),
                must_change_password=True
            )
            media1 = User(
                id="MEDIA-01",
                name="Demo Media",
                email="media1@example.org",

                role=RoleEnum.MEDIA,
                password_hash=hash_password(secrets.token_urlsafe(24)),
                must_change_password=True
            )
            stu1 = User(
                id="900001",
                name="Demo Student One",
                email="stu1@example.org",

                role=RoleEnum.STUDENT,
                password_hash=hash_password(secrets.token_urlsafe(24)),
                must_change_password=True,
                assigned_supporter_id="SUP-01",
                assigned_hr_id="HR-01"
            )
            stu2 = User(
                id="900002",
                name="Demo Student Two",
                email="stu2@example.org",

                role=RoleEnum.STUDENT,
                password_hash=hash_password(secrets.token_urlsafe(24)),
                must_change_password=True,
                assigned_supporter_id="SUP-01",
                assigned_hr_id="HR-01"
            )
            stu3 = User(
                id="900003",
                name="Demo Student Three",
                email="stu3@example.org",

                role=RoleEnum.STUDENT,
                password_hash=hash_password(secrets.token_urlsafe(24)),
                must_change_password=True,
                assigned_supporter_id="SUP-02",
                assigned_hr_id="HR-01"
            )

            db.add_all([admin, instructor, sup1, sup2, hr1, media1])
            db.flush()
            db.add_all([stu1, stu2, stu3])
            db.flush()

            # Tasks
            if db.query(Task).count() == 0:
                now = get_egypt_now()
                task1 = Task(
                    title="تاسك 1: تطبيق خوارزمية الترتيب الفقاعي (Bubble Sort)",
                    description="قم بكتابة دالة تفاعلية بلغة Python تقوم بترتيب مصفوفة من الأرقام الصحيحة تصاعدياً وترجع المصفوفة المرتّبة.",
                    instructor_id="INST-01",
                    deadline=now + timedelta(days=7),
                    max_score=100.0
                )
                task2 = Task(
                    title="تاسك 2: حساب رصيد الحساب البنكي (Bank Account)",
                    description="اكتب فئة (Class) تمثل حساباً بنكياً يحتوي على العمليات الأساسية: الإيداع، السحب، واستعلام الرصيد.",
                    instructor_id="INST-01",
                    deadline=now + timedelta(days=14),
                    max_score=100.0
                )
                db.add_all([task1, task2])

            # Sessions
            if db.query(SessionSchedule).count() == 0:
                now = get_egypt_now()
                sess1 = SessionSchedule(
                    title="السيشن الأولى: التراكيب الهيكلية والخوارزميات",
                    description="مراجعة شاملة لأساسيات الخوارزميات وتأهيل المجموعات.",
                    instructor_id="INST-01",
                    date_time=now + timedelta(days=2),
                    location_or_link="قاعة 104 - مبنى الحواسيب"
                )
                db.add(sess1)

            db.commit()

            if not os.environ.get("CODEGUARD_DEMO_PASSWORD"):
                print(f"Local demo login: {admin.id} / {demo_admin_password}")
            print("[OK] LMS Initial Database Seeded Successfully!")
    finally:
        db.close()

if __name__ == "__main__":
    seed_initial_database()
    print("\n" + "="*60)
    print("Starting CodeGuard LMS Server...")
    print("Open Browser at: http://127.0.0.1:8000")
    print("="*60 + "\n")
    uvicorn.run("src.lms.main:app", host="127.0.0.1", port=8000, reload=True)
