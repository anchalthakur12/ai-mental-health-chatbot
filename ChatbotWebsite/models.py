
from datetime import datetime
from ChatbotWebsite import db, login_manager
from flask_login import UserMixin
from itsdangerous.url_safe import URLSafeTimedSerializer as Serializer
from flask import current_app


# Load user for Flask-Login
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# User model
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)
    profile_image = db.Column(db.String(20), nullable=False, default='default.jpg')

    # Emergency/Trusted Contact Info
    emergency_contact_name = db.Column(db.String(100))
    emergency_contact_email = db.Column(db.String(120))
    trusted_contact_phone = db.Column(db.String(20), nullable=True)
    trusted_contact_whatsapp = db.Column(db.String(20), nullable=True)

    # Relationships
    messages = db.relationship('ChatMessage', backref='user', lazy=True)
    journals = db.relationship('Journal', backref='user', lazy=True)
    test_history = db.relationship('UserTestHistory', backref='user', lazy=True)
    recommendations = db.relationship('UserPsychologistRecommendation', backref='user', lazy=True)

    def get_reset_token(self):
        s = Serializer(current_app.config['SECRET_KEY'])
        return s.dumps({'user_id': self.id})

    @staticmethod
    def verify_reset_token(token):
        s = Serializer(current_app.config['SECRET_KEY'])
        try:
            user_id = s.loads(token, max_age=1800)['user_id']
        except Exception:
            return None
        return User.query.get(user_id)

    def __repr__(self):
        return f'User({self.username}, {self.email})'


# Chat message model
class ChatMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sender = db.Column(db.String(5), nullable=False)  # 'bot' or 'user'
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.now)
    message = db.Column(db.String(3000), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def __repr__(self):
        return f'ChatMessage({self.sender}, {self.timestamp}, {self.message})'


# Journal model
class Journal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.now)
    mood = db.Column(db.String(30), nullable=False)
    content = db.Column(db.String(3000), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def __repr__(self):
        return f'Journal({self.timestamp}, {self.mood}, {self.content})'


# Mental Health Test History
class UserTestHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, index=True)
    test_type = db.Column(db.String(50), nullable=False, index=True)
    severity = db.Column(db.String(20), nullable=False, index=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'UserTestHistory({self.test_type}, {self.severity}, {self.timestamp})'


# Psychologist Recommendation Database
class Psychologist(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    specialization = db.Column(db.String(50), nullable=False)  # e.g., Anxiety, Depression
    severity_level = db.Column(db.String(10), nullable=False)  # mild/moderate/severe
    location = db.Column(db.String(100), nullable=False, default="Online")
    contact_link = db.Column(db.String(300), nullable=False)

    recommendations = db.relationship('UserPsychologistRecommendation', backref='psychologist', lazy=True)

    def __repr__(self):
        return f'Psychologist({self.name}, {self.specialization}, {self.severity_level})'


# Tracks which psychologist was recommended to which user
class UserPsychologistRecommendation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    psychologist_id = db.Column(db.Integer, db.ForeignKey('psychologist.id'), nullable=False)
    reason = db.Column(db.String(100))  # e.g., "Severe anxiety"
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'UserPsychologistRecommendation(User {self.user_id}, Psychologist {self.psychologist_id}, {self.reason})'
