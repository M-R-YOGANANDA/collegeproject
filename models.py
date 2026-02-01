# from flask_sqlalchemy import SQLAlchemy

# db = SQLAlchemy()

# class Role(db.Model):
#     __tablename__ = 'roles'
#     id = db.Column(db.Integer, primary_key=True)
#     role_name = db.Column(db.String(50), unique=True, nullable=False)

# class User(db.Model):
#     __tablename__ = 'users'
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(120), unique=True, nullable=False)
#     password_hash = db.Column(db.String(255), nullable=False)
#     role_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
#     department = db.Column(db.String(100))
#     is_active = db.Column(db.Boolean, default=True)

#     role = db.relationship('Role')


# class Setting(db.Model):
#     __tablename__ = 'settings'
#     id = db.Column(db.Integer, primary_key=True)
#     key = db.Column(db.String(128), unique=True, nullable=False)
#     value = db.Column(db.String(255), nullable=True)

#     @staticmethod
#     def get(key, default=None):
#         s = Setting.query.filter_by(key=key).first()
#         if s:
#             return s.value
#         return default

#     @staticmethod
#     def set(key, value):
#         s = Setting.query.filter_by(key=key).first()
#         if s:
#             s.value = value
#         else:
#             s = Setting(key=key, value=value)
#             db.session.add(s)
#         db.session.commit()


# # class Attendance(db.Model):
# #     __tablename__ = "attendance"

# #     attendance_id = db.Column(db.Integer, primary_key=True)
# #     student_id = db.Column(db.Integer, nullable=False)
# #     month = db.Column(db.String(10), nullable=False)
# #     year = db.Column(db.Integer, nullable=False)
# #     attended_days = db.Column(db.Integer, nullable=False)
# #     total_days = db.Column(db.Integer, nullable=False)
# #     entered_by = db.Column(db.Integer, nullable=False)
# #     is_locked = db.Column(db.Boolean, default=True)


# class Setting(db.Model):
#     __tablename__ = 'settings'
#     id = db.Column(db.Integer, primary_key=True)
#     key = db.Column(db.String(100), unique=True, nullable=False)
#     value = db.Column(db.String(255), nullable=True)

#     @staticmethod
#     def get(key, default=None):
#         s = Setting.query.filter_by(key=key).first()
#         return s.value if s else default

#     @staticmethod
#     def set(key, value):
#         s = Setting.query.filter_by(key=key).first()
#         if not s:
#             s = Setting(key=key, value=value)
#             db.session.add(s)
#         else:
#             s.value = value
#         db.session.commit()




from extensions import db

# Role model for user roles
class Role(db.Model):
    __tablename__ = 'roles'
    id = db.Column(db.Integer, primary_key=True)
    role_name = db.Column(db.String(50), unique=True, nullable=False)

    def __repr__(self):
        return f"<Role {self.role_name}>"


# User model
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
    department = db.Column(db.String(100))
    is_active = db.Column(db.Boolean, default=True)

    role = db.relationship('Role')

    def __repr__(self):
        return f"<User {self.email}>"


# Simple key/value settings table (used for maintenance flag etc.)
class Setting(db.Model):
    __tablename__ = 'settings'
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(128), unique=True, nullable=False)
    value = db.Column(db.String(255), nullable=True)

    @staticmethod
    def get(key, default=None):
        s = Setting.query.filter_by(key=key).first()
        return s.value if s else default

    @staticmethod
    def set(key, value):
        s = Setting.query.filter_by(key=key).first()
        if not s:
            s = Setting(key=key, value=value)
            db.session.add(s)
        else:
            s.value = value
        db.session.commit()


# Optional Student model if the project stores students in a dedicated table
class Student(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)
    roll_no = db.Column(db.String(50), unique=True, nullable=True)
    name = db.Column(db.String(120), nullable=False)
    branch = db.Column(db.String(100))
    year = db.Column(db.String(20))

    def __repr__(self):
        return f"<Student {self.name}>"
