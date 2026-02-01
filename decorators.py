from functools import wraps
from flask import session, redirect, url_for, abort
from models import Setting


def _maintenance_enabled():
    try:
        val = Setting.get('maintenance_mode', '0')
        return str(val) == '1'
    except Exception:
        return False


def role_required(*roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            # If maintenance mode is enabled, only admin may proceed
            if _maintenance_enabled():
                if session.get('role') != 'admin':
                    # if not logged in, send to login; otherwise forbid
                    if 'role' not in session:
                        return redirect(url_for('auth.login'))
                    abort(403)

            if 'role' not in session:
                return redirect(url_for('auth.login'))
            if session['role'] not in roles:
                abort(403)
            return fn(*args, **kwargs)
        return wrapper
    return decorator
from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash
from sqlalchemy.exc import IntegrityError
from sqlalchemy import func, text

from models import db, User, Role
from models import Setting
from decorators import role_required

admin = Blueprint('admin', __name__)


# ------------------------
# Admin dashboard
# ------------------------
@admin.route('/admin')
@role_required('admin')
def admin_dashboard():
    users = User.query.all()
    current_user = None
    # get currently logged-in user from session if available
    user_id = session.get('user_id')
    if user_id:
        current_user = User.query.get(user_id)

    # dynamic counts for dashboard
    hod_count = User.query.join(Role).filter(Role.role_name == 'hod').count()
    # prefer counting from a dedicated students table if it exists; otherwise fall back to users with role 'student'
    staff_count = User.query.join(Role).filter(Role.role_name == 'staff').count()
    student_count = User.query.join(Role).filter(Role.role_name == 'student').count()

    # try to read an actual students table if present (some deployments use a separate students table)
    try:
        # raw SQL count — prefer a dedicated students table if present
        result = db.session.execute(text('SELECT COUNT(*) FROM students'))
        students_table_count = result.scalar() or 0
        students_count = int(students_table_count)
    except Exception:
        # fallback to role-based count (users with student role)
        students_count = student_count or 0

    # try to count distinct branches from students table first
    try:
        branch_result = db.session.execute(text('SELECT COUNT(DISTINCT branch) FROM students'))
        branch_count = int(branch_result.scalar() or 0)
    except Exception:
        # fallback to distinct departments recorded on users
        branch_count = db.session.query(func.count(func.distinct(User.department))).filter(User.department != None).scalar() or 0

    return render_template(
        'admin.html',
        users=users,
        current_user=current_user,
        hod_count=hod_count,
        students_count=students_count,
        staff_count=staff_count,
        branch_count=branch_count
    )


@admin.route('/admin/set-maintenance', methods=['POST'])
@role_required('admin')
def set_maintenance():
    """Enable or disable maintenance mode. Expects form or JSON param 'enabled' = '1' or '0' / true/false."""
    enabled = request.form.get('enabled') if request.form else None
    if enabled is None:
        data = request.get_json(silent=True) or {}
        enabled = data.get('enabled')

    # normalize
    enabled_bool = False
    if isinstance(enabled, str):
        enabled_bool = enabled in ('1', 'true', 'True', 'yes', 'on')
    elif isinstance(enabled, bool):
        enabled_bool = enabled

    Setting.set('maintenance_mode', '1' if enabled_bool else '0')

    return ('', 204)


# ------------------------
# Toggle active/inactive
# ------------------------
@admin.route('/admin/toggle-user/<int:user_id>')
@role_required('admin')
def toggle_user(user_id):
    user = User.query.get_or_404(user_id)
    user.is_active = not user.is_active
    db.session.commit()
    return redirect(url_for('admin.admin_dashboard'))


# ------------------------
# Create user
# ------------------------
@admin.route('/admin/create-user', methods=['GET', 'POST'])
@role_required('admin')
def create_user():

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        # role is provided as role name from the form (e.g. 'admin', 'hod', 'staff')
        role_name = request.form.get('role')
        department = request.form.get('department')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        # check duplicate email
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            return render_template(

            'create_user.html',
            error="Email already exists. Use a different email.",
            roles=Role.query.all()
        )

        # validate passwords
        if not password:
            return render_template('create_user.html', error="Password is required.", roles=Role.query.all())
        if password != confirm_password:
            return render_template('create_user.html', error="Passwords do not match.", roles=Role.query.all())

        # resolve role name to role id
        role_obj = None
        if role_name:
            role_obj = Role.query.filter_by(role_name=role_name).first()
        if not role_obj:
            return render_template('create_user.html', error="Invalid role selected.", roles=Role.query.all())

        password_hash = generate_password_hash(password)

        user = User(
            name=name,
            email=email,
            role_id=role_obj.id,
            department=department,
            password_hash=password_hash
        )

        try:
            db.session.add(user)
            db.session.commit()
            return redirect(url_for('admin.admin_dashboard'))

        except IntegrityError:
            db.session.rollback()
            return render_template(
                'create_user.html',
                error="Duplicate email not allowed.",
                roles=Role.query.all()
            )

    return render_template('create_user.html', error=None, roles=Role.query.all())
