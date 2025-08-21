from app import create_app
from app.models import db, User
import secrets
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    # Create all tables
    db.create_all()
    print("All tables checked/created successfully")

    # Check if any user exists
    if not User.query.first():
        # Generate random password
        username = "admin"
        password = secrets.token_urlsafe(8)  # random 8-character password

        # Hash the password
        hashed_password = generate_password_hash(password)

        # Create admin user
        admin_user = User(
            type="admin",
            full_name="Administrator",
            username=username,
            email="admin@example.com",
            password=hashed_password,
            submitted_by=None
        )
        db.session.add(admin_user)
        db.session.commit()

        print("Default admin user created!")
        print(f"Username: {username}")
        print(f"Password: {password}")  # Display in terminal only

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
# This script initializes the Flask application, creates the database tables, and sets up a default admin user if none exists.
# It uses SQLAlchemy for ORM and Werkzeug for password hashing.