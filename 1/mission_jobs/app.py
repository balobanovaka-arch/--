from flask import Flask, render_template
from models import db, Jobs, User

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///missions.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Создание таблиц и добавление тестовых данных (при первом запуске)
with app.app_context():
    db.create_all()
    # Добавляем тестовых пользователей и работы, если их нет
    if not User.query.first():
        user1 = User(first_name='Andy', last_name='Weir')
        user2 = User(first_name='Sean', last_name='Bean')
        db.session.add_all([user1, user2])
        db.session.commit()

        job1 = Jobs(job='Разработка системы жизнеобеспечения', team_leader=user1.id,
                    work_size=120, collaborators='2,3,5', is_finished=False)
        job2 = Jobs(job='Строительство теплиц', team_leader=user2.id,
                    work_size=80, collaborators='1,4', is_finished=True)
        db.session.add_all([job1, job2])
        db.session.commit()

@app.route('/jobs')
def show_jobs():
    all_jobs = Jobs.query.all()
    return render_template('jobs.html', jobs=all_jobs)

@app.route('/')
def index():
    return render_template('jobs.html', jobs=Jobs.query.all())

if __name__ == '__main__':
    app.run(debug=True)