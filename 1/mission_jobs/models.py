from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    # другие поля (email, age, address и т.д.) – не обязательны для этой задачи
    jobs = db.relationship('Jobs', backref='responsible', foreign_keys='Jobs.team_leader')

class Jobs(db.Model):
    __tablename__ = 'jobs'
    id = db.Column(db.Integer, primary_key=True)
    job = db.Column(db.String(100), nullable=False)
    team_leader = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    work_size = db.Column(db.Integer, nullable=False)
    collaborators = db.Column(db.String(200), nullable=True)  # список id через запятую
    is_finished = db.Column(db.Boolean, default=False)