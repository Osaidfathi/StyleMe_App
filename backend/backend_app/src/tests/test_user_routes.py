import unittest
import json
from src.main import app, db
from src.models.user import User

class UserRoutesTest(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_create_user_duplicate(self):
        # Create a user first
        user = User(username='testuser', email='test@example.com')
        with app.app_context():
            db.session.add(user)
            db.session.commit()

        # Try to create another user with the same username
        response = self.app.post('/api/users',
                                 data=json.dumps(dict(username='testuser', email='another@example.com')),
                                 content_type='application/json')
        self.assertEqual(response.status_code, 409)

        # Try to create another user with the same email
        response = self.app.post('/api/users',
                                 data=json.dumps(dict(username='anotheruser', email='test@example.com')),
                                 content_type='application/json')
        self.assertEqual(response.status_code, 409)

    def test_create_user_with_no_username_or_email(self):
        # Try to create another user with no username
        response = self.app.post('/api/users',
            data=json.dumps(dict(email='another@example.com')),
            content_type='application/json')
        self.assertEqual(response.status_code, 400)

        # Try to create another user with no email
        response = self.app.post('/api/users',
            data=json.dumps(dict(username='anotheruser')),
            content_type='application/json')
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
