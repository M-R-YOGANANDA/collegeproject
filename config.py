class Config:
    SECRET_KEY = "change-this-secret"
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:root@localhost:3306/student_batch_management"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "super-secret-key"
    FRONTEND_API_TOKEN = "frontend-secret-123"  # move to env later
