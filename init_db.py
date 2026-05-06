from app import app, db, User
from werkzeug.security import generate_password_hash

def init_db():
    with app.app_context():
        db.create_all()

        # Создаем администратора только если его еще нет.
        admin = User.query.filter_by(email='admin@swagcraft.com').first()
        if not admin:
            admin = User(
                username='admin',
                email='admin@swagcraft.com',
                password=generate_password_hash('admin123'),
                is_admin=True
            )
            db.session.add(admin)

        db.session.commit()

if __name__ == '__main__':
    init_db() 