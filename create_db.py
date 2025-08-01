from app import create_app, db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app()
with app.app_context():
    db.create_all()
    # Create admin if not present
    if not User.query.filter_by(is_admin=True).first():
        admin = User(
            email='admin@gmail.com',
            full_name='Super Admin',
            password=generate_password_hash('Admin123'),
            is_admin=True
        )
        db.session.add(admin)
        db.session.commit()
    print("Database initialized, admin user created.")
