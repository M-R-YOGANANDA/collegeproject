# # from flask import Flask, render_template, request, redirect, url_for
# # from db import get_db

# # app = Flask(__name__)


# # # VIEW BATCH ALLOCATION
# # # -------------------------------

# # ####------------------------------------ batches allocation ishere ---------------=----------

# # @app.route("/manual_batch")
# # def manual_batch():
# #     db = get_db()
# #     cur = db.cursor(dictionary=True)

# #     cur.execute("""
# #         SELECT *
# #         FROM students
# #         WHERE student_id NOT IN (
# #             SELECT student_id FROM student_batch
# #         )
# #         ORDER BY roll_no
# #     """)

# #     students = cur.fetchall()

# #     cur.close()
# #     db.close()

# #     return render_template("manual_batch.html", students=students)





# # @app.route("/create_manual_batch", methods=["POST"])
# # def create_manual_batch():
# #     batch_name = request.form["batch_name"]
# #     selected_students = request.form.getlist("students")

# #     if not selected_students:
# #         return "No students selected", 400

# #     db = get_db()
# #     cur = db.cursor()

# #     # Create batch
# #     cur.execute(
# #         "INSERT INTO batches (batch_name, batch_size) VALUES (%s, %s)",
# #         (batch_name, len(selected_students))
# #     )
# #     batch_id = cur.lastrowid

# #     # Assign students safely
# #     for student_id in selected_students:
# #         cur.execute("""
# #             INSERT IGNORE INTO student_batch (student_id, batch_id)
# #             VALUES (%s, %s)
# #         """, (student_id, batch_id))

# #     db.commit()
# #     cur.close()
# #     db.close()

# #     return redirect("/batches")


# # @app.route("/remove_student/<int:student_id>", methods=["POST"])
# # def remove_student(student_id):
# #     db = get_db()
# #     cur = db.cursor()

# #     cur.execute(
# #         "DELETE FROM student_batch WHERE student_id = %s",
# #         (student_id,)
# #     )

# #     db.commit()
# #     cur.close()
# #     db.close()

# #     return redirect("/batches")



# # @app.route("/move_student", methods=["POST"])
# # def move_student():
# #     student_id = request.form["student_id"]
# #     new_batch_id = request.form["batch_id"]

# #     db = get_db()
# #     cur = db.cursor()

# #     cur.execute("""
# #         UPDATE student_batch
# #         SET batch_id = %s
# #         WHERE student_id = %s
# #     """, (new_batch_id, student_id))

# #     db.commit()
# #     cur.close()
# #     db.close()

# #     return redirect("/batches")




# # @app.route("/batches")
# # def view_batches():
# #     db = get_db()
# #     cur = db.cursor(dictionary=True)

# #     # Students with their batches
# #     cur.execute("""
# #         SELECT s.student_id, s.roll_no, s.name,
# #                b.batch_id, b.batch_name
# #         FROM students s
# #         JOIN student_batch sb ON s.student_id = sb.student_id
# #         JOIN batches b ON sb.batch_id = b.batch_id
# #         ORDER BY b.batch_name, s.roll_no
# #     """)
# #     data = cur.fetchall()

# #     # All batches (for move dropdown)
# #     cur.execute("SELECT batch_id, batch_name FROM batches")
# #     batches = cur.fetchall()

# #     cur.close()
# #     db.close()

# #     return render_template("batches.html", data=data, batches=batches)

# # ########------------------------------till here---------------------------------------------------












# from flask import Flask, render_template
# from config import Config
# from models import db
# from auth import auth
# from decorators import role_required



# from flask import Blueprint, render_template, request, redirect, url_for
# from werkzeug.security import generate_password_hash
# from models import db, User, Role
# from decorators import role_required


# from flask import Flask
# from config import Config
# from models import db
# from auth import auth
# from admin import admin   # 👈 IMPORTANT

# app = Flask(__name__)
# app.config.from_object(Config)

# db.init_app(app)

# # REGISTER BLUEPRINTS
# app.register_blueprint(auth)
# app.register_blueprint(admin)  # 👈 THIS LINE WAS MISSING

# if __name__ == '__main__':
#     app.run(debug=True)









# from flask import Flask, render_template
# from config import Config
# from models import db
# from auth import auth
# from admin import admin
# from decorators import role_required

# app = Flask(__name__)
# app.config.from_object(Config)

# db.init_app(app)

# # register blueprints
# app.register_blueprint(auth)
# app.register_blueprint(admin)

# @app.route('/test')
# def test():
#     return "Flask is working"

# @app.route('/hod')
# @role_required('hod')
# def hod_dashboard():
#     return render_template('hod.html')

# @app.route('/staff')
# @role_required('staff')
# def staff_dashboard():
#     return render_template('staff.html')

# @app.errorhandler(403)
# def forbidden(e):
#     return render_template('403.html'), 403









# @app.route('/test')
# def test():
#     return "Flask is working"


# admin = Blueprint('admin', __name__)

# @admin.route('/admin')
# @role_required('admin')
# def admin_dashboard():
#     users = User.query.all()
#     return render_template('admin.html', users=users)


# @admin.route('/admin/create-user', methods=['POST'])
# @role_required('admin')
# def create_user():
#     name = request.form['name']
#     email = request.form['email']
#     role_id = request.form['role_id']
#     department = request.form.get('department')
#     password = "test123"  # development password

#     password_hash = generate_password_hash(password)

#     user = User(
#         name=name,
#         email=email,
#         role_id=role_id,
#         department=department,
#         password_hash=password_hash
#     )

#     db.session.add(user)
#     db.session.commit()

#     return redirect(url_for('admin.admin_dashboard'))


# @admin.route('/admin/toggle-user/<int:user_id>')
# @role_required('admin')
# def toggle_user(user_id):
#     user = User.query.get_or_404(user_id)
#     user.is_active = not user.is_active
#     db.session.commit()
#     return redirect(url_for('admin.admin_dashboard'))  










# if __name__ == '__main__':
#     app.run(debug=True)












# # # -------------------------------
# # # RUN SERVER
# # # -------------------------------
# # if __name__ == "__main__":
# #     app.run(debug=True)








from flask import Flask, render_template
from config import Config
from extensions import db
from auth import auth
from admin import admin
from decorators import role_required
from api import api


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # initialize extensions
    db.init_app(app)

    # register blueprints
    app.register_blueprint(api, url_prefix="/api")
    app.register_blueprint(auth)
    app.register_blueprint(admin)

    @app.route('/test')
    def test():
        return "Flask is working"

    @app.route('/hod')
    @role_required('hod')
    def hod_dashboard():
        return render_template('hod.html')

    @app.route('/staff')
    @role_required('staff')
    def staff_dashboard():
        return render_template('staff.html')

    @app.errorhandler(403)
    def forbidden(e):
        return render_template('403.html'), 403

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)