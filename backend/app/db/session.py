from sqlmodel import create_engine, Session
import os

# تحديد مسار قاعدة البيانات - سننشئها في مجلد backend الرئيسي
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sqlite_file_name = "dev.db"
sqlite_url = f"sqlite:///{os.path.join(BASE_DIR, sqlite_file_name)}"

# إنشاء المحرك (Engine)
# check_same_thread=False ضروري جداً لـ SQLite مع FastAPI
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

def get_session():
    with Session(engine) as session:
        yield session