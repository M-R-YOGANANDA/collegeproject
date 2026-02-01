from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import check_password_hash
from models import User, db

auth = Blueprint('auth', __name__)

@auth.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        user = User.query.filter_by(email=email, is_active=True).first()

        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id
            session['role'] = user.role.role_name
            session['department'] = user.department

            if user.role.role_name == 'admin':
                return redirect('/admin')
            elif user.role.role_name == 'hod':
                return redirect('/hod')
            elif user.role.role_name == 'staff':
                return redirect('/staff')

        # On invalid credentials: re-render the login page (no redirect)
        # and pass an error message so the page can show an alert and
        # clear the input fields client-side.
        error = "Invalid credentials. Please check your email and password."
        return render_template('login.html', error=error)

    return render_template('login.html')


@auth.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))
