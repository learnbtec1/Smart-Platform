import sys
import os

# إضافة المجلد الحالي إلى مسارات بايثون لضمان رؤية مجلد app
sys.path.append(os.getcwd())

try:
    from sqlmodel import SQLModel
    # engine moved/defined in app.database — import from there
    from app.database import engine
    # استيراد الموديلات ليتعرف عليها SQLModel
    from app.models import User, Item, Assignment, Submission, Assessment, LearningMaterial, StudentProgress, KnowledgeItem
    
    print("🚀 جاري تهيئة قاعدة بيانات Neural Core 2200...")
    SQLModel.metadata.create_all(engine)
    print("✅ تم تحديث الجداول بنجاح يا دكتور حمزة! عمود is_teacher أصبح جاهزاً الآن.")

except Exception as e:
    print(f"❌ حدث خطأ أثناء التحديث: {e}")