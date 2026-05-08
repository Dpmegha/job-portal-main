from flask import Flask, render_template, request, flash, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin, login_user, logout_user, login_required, LoginManager, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import pymysql

pymysql.install_as_MySQLdb()

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:root@localhost/p_job'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Login Manager
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# =========================
# MODELS
# =========================

# User Model
class Users(UserMixin, db.Model):
    __tablename__ = 'users'

    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    email = db.Column(db.String(100), unique=True, nullable=False)

    # FIXED PASSWORD LENGTH
    password = db.Column(db.String(255), nullable=False)

    contact = db.Column(db.String(100))
    address = db.Column(db.String(100))

    def get_id(self):
        return str(self.user_id)


# Skill Model
class Skill(db.Model):
    __tablename__ = 'skill'

    skill_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    user_skill = db.Column(db.String(1000))

    def get_id(self):
        return str(self.skill_id)


# Company Model
class Company(db.Model):
    __tablename__ = 'company'

    c_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, nullable=False)
    requirements = db.Column(db.String(255))
    company_name = db.Column(db.String(100))
    location = db.Column(db.String(100))
    contact = db.Column(db.String(100))

    def get_id(self):
        return str(self.c_id)


# Resume Model
class Resume(db.Model):
    __tablename__ = 'resume'

    r_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)

    # FIXED RESUME LENGTH
    r_detail = db.Column(db.String(1000), nullable=False)

    def get_id(self):
        return str(self.r_id)


# Courses Model
class Courses(db.Model):
    __tablename__ = 'courses'

    course_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    course_name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    duration = db.Column(db.Integer)


# =========================
# LOGIN MANAGER
# =========================

@login_manager.user_loader
def load_user(user_id):
    return Users.query.get(int(user_id))


# =========================
# ROUTES
# =========================

@app.route('/')
def home():
    return render_template('home.html')


@app.route('/about')
def about():
    return render_template('about.html')


# =========================
# LOGIN
# =========================

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form.get('email')
        password = request.form.get('password')

        user = Users.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            login_user(user)

            flash("Login Successful", "success")

            return redirect(url_for('user'))

        else:
            flash("Invalid Email or Password", "danger")

    return render_template('login.html')


# =========================
# SIGNUP
# =========================

@app.route('/signup', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        contact = request.form.get('contact')
        address = request.form.get('address')

        existing_user = Users.query.filter_by(email=email).first()

        if existing_user:

            flash("Email Already Exists", "warning")
            return redirect(url_for('signup'))

        hashed_password = generate_password_hash(password)

        new_user = Users(
            username=username,
            email=email,
            password=hashed_password,
            contact=contact,
            address=address
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Signup Successful! Please Login", "success")

        return redirect(url_for('login'))

    return render_template('signup.html')


# =========================
# USER PAGE
# =========================

@app.route('/user', methods=['GET', 'POST'])
@login_required
def user():

    if request.method == 'POST':

        current_user.contact = request.form.get('contact')
        current_user.address = request.form.get('address')

        db.session.commit()

        flash("User Details Updated Successfully", "success")

        return redirect(url_for('upload_resume'))

    user_details = {
        'username': current_user.username,
        'email': current_user.email,
        'contact': current_user.contact,
        'address': current_user.address
    }

    return render_template('user.html', user_details=user_details)


# =========================
# RESUME
# =========================

@app.route('/resume', methods=['GET', 'POST'])
@login_required
def upload_resume():

    existing_resume = Resume.query.filter_by(user_id=current_user.user_id).first()

    if request.method == 'POST':

        detail = request.form.get('details')

        if detail:

            if existing_resume:

                existing_resume.r_detail = detail

            else:

                new_resume = Resume(
                    r_detail=detail,
                    user_id=current_user.user_id
                )

                db.session.add(new_resume)

            db.session.commit()

            flash("Resume Added Successfully", "success")

            return redirect(url_for('input_skill'))

        else:

            flash("Please Enter Resume Details", "danger")

    return render_template('resume.html', existing_resume=existing_resume)


# =========================
# SKILLS
# =========================

@app.route('/skill', methods=['GET', 'POST'])
@login_required
def input_skill():

    if request.method == 'POST':

        skills = [
            request.form.get('skill1'),
            request.form.get('skill2'),
            request.form.get('skill3')
        ]

        skills = [skill for skill in skills if skill]

        current_user_skills = Skill.query.filter_by(
            user_id=current_user.user_id
        ).first()

        if current_user_skills:

            current_user_skills.user_skill = ", ".join(skills)

        else:

            new_skill = Skill(
                user_id=current_user.user_id,
                user_skill=", ".join(skills)
            )

            db.session.add(new_skill)

        db.session.commit()

        flash("Skills Saved Successfully", "success")

        return redirect(url_for('status'))

    return render_template('skill.html')


# =========================
# STATUS
# =========================

@app.route('/status')
@login_required
def status():

    matched_users = []

    companies = Company.query.all()

    user_skills = Skill.query.filter_by(
        user_id=current_user.user_id
    ).all()

    for company in companies:

        for user in user_skills:

            user_skills_list = [
                skill.strip().lower()
                for skill in user.user_skill.split(',')
            ]

            company_requirements = [
                skill.strip().lower()
                for skill in company.requirements.split(',')
            ]

            if any(skill in company_requirements for skill in user_skills_list):

                matched_users.append({
                    'user_name': current_user.username,
                    'company_name': company.company_name,
                    'contact': company.contact,
                    'address': company.location
                })

                break

    if matched_users:

        return render_template(
            'status.html',
            matched_users=matched_users
        )

    else:

        # FIXED ERROR HERE
        return redirect(url_for('add_course'))


# =========================
# COURSES
# =========================

@app.route('/course')
def add_course():

    courses = Courses.query.all()

    return render_template(
        'course.html',
        courses=courses
    )


# =========================
# LOGOUT
# =========================

@app.route('/logout')
def logout():

    logout_user()

    flash("Logout Successful", "success")

    return redirect(url_for('login'))


# =========================
# CREATE DATABASE TABLES
# =========================

with app.app_context():
    db.create_all()


# =========================
# RUN APP
# =========================

if __name__ == '__main__':
    app.run(debug=True)
