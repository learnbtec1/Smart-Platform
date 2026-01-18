import sys
import os
from sqlmodel import Session, select

# ضبط المسار ليتعرف بايثون على مجلد app
sys.path.append(os.getcwd())

from app.db.session import engine
from app.models import User
from app.core.security import get_password_hash

def create_admin_user():
    # بيانات حسابك - يمكنك تغييرها كما تشاء
    email = "admin@btec.edu.jo"
    full_name = "Dr. Hamza - BTEC Manager"
    password = "Hamza2026_Secure" # كلمة المرور الخاصة بك

    with Session(engine) as session:
        # التأكد من أن الحساب غير موجود مسبقاً
        existing_user = session.exec(select(User).where(User.email == email)).first()
        
        if existing_user:
            print(f"⚠️ الحساب {email} موجود بالفعل!")
            return

        # إنشاء الكائن وتشفير كلمة المرور
        new_user = User(
            email=email,
            full_name=full_name,
            hashed_password=get_password_hash(password),
            is_active=True,
            is_superuser=True, # صلاحيات مدير النظام
            is_teacher=True    # صلاحيات المعلم (التي أضفناها للتو)
        )

        session.add(new_user)
        session.commit()
        print(f"🚀 ✅ تم إنشاء حساب الدكتور حمزة بنجاح!")
        print(f"📧 الإيميل: {email}")
        print(f"🔑 كلمة المرور: {password}")

if __name__ == "__main__":
    create_admin_user()