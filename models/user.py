# User Authentication Model
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from database import db

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    
    # Profile Information
    job_title = db.Column(db.String(100))
    industry = db.Column(db.String(50))
    experience_level = db.Column(db.String(20))
    location = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    linkedin_url = db.Column(db.String(200))
    
    # Account Status
    is_active = db.Column(db.Boolean, default=True)
    is_verified = db.Column(db.Boolean, default=False)
    verification_token = db.Column(db.String(100))
    
    # Subscription & Limits
    subscription_tier = db.Column(db.String(20), default='free')  # free, premium, enterprise
    analyses_used = db.Column(db.Integer, default=0)
    analyses_limit = db.Column(db.Integer, default=5)  # Free tier limit
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    resumes = db.relationship('Resume', backref='user', lazy=True, cascade='all, delete-orphan')
    analyses = db.relationship('Analysis', backref='user', lazy=True, cascade='all, delete-orphan')
    job_applications = db.relationship('JobApplication', backref='user', lazy=True, cascade='all, delete-orphan')
    skill_trackers = db.relationship('SkillTracker', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def __init__(self, email, username, password, first_name, last_name):
        self.email = email.lower()
        self.username = username
        self.set_password(password)
        self.first_name = first_name
        self.last_name = last_name
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if provided password matches hash"""
        return check_password_hash(self.password_hash, password)
    
    def get_full_name(self):
        """Get user's full name"""
        return f"{self.first_name} {self.last_name}"
    
    def get_analyses_remaining(self):
        """Get remaining analyses for current billing period"""
        return max(0, self.analyses_limit - self.analyses_used)
    
    def can_analyze(self):
        """Check if user can perform analysis"""
        if self.subscription_tier == 'premium' or self.subscription_tier == 'enterprise':
            return True
        return self.get_analyses_remaining() > 0
    
    def increment_analysis_count(self):
        """Increment analysis usage count"""
        self.analyses_used += 1
        db.session.commit()
    
    def to_dict(self):
        """Convert user to dictionary"""
        return {
            'id': self.id,
            'email': self.email,
            'username': self.username,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'full_name': self.get_full_name(),
            'job_title': self.job_title,
            'industry': self.industry,
            'experience_level': self.experience_level,
            'location': self.location,
            'phone': self.phone,
            'linkedin_url': self.linkedin_url,
            'subscription_tier': self.subscription_tier,
            'analyses_used': self.analyses_used,
            'analyses_limit': self.analyses_limit,
            'analyses_remaining': self.get_analyses_remaining(),
            'is_verified': self.is_verified,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'last_login': self.last_login.isoformat() if self.last_login else None
        }
    
    def __repr__(self):
        return f'<User {self.username}: {self.email}>'

# Password Reset OTP Model
class PasswordResetOTP(db.Model):
    __tablename__ = 'password_reset_otps'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    otp = db.Column(db.String(6), nullable=False)
    expires_at = db.Column(db.DateTime, nullable=False)
    used = db.Column(db.Boolean, default=False)
    attempts = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref='password_reset_otps')
    
    def is_expired(self):
        """Check if OTP is expired"""
        return datetime.utcnow() > self.expires_at
    
    def is_valid(self):
        """Check if OTP is valid and unused"""
        return not self.used and not self.is_expired() and self.attempts < 5
    
    def verify_otp(self, otp_input):
        """Verify OTP with rate limiting"""
        self.attempts += 1
        db.session.commit()
        
        if not self.is_valid():
            return False
        
        return self.otp == otp_input

# Email Verification OTP Model  
class EmailVerificationOTP(db.Model):
    __tablename__ = 'email_verification_otps'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    otp = db.Column(db.String(6), nullable=False)
    expires_at = db.Column(db.DateTime, nullable=False)
    used = db.Column(db.Boolean, default=False)
    attempts = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref='email_verification_otps')
    
    def is_expired(self):
        return datetime.utcnow() > self.expires_at
    
    def is_valid(self):
        return not self.used and not self.is_expired() and self.attempts < 5
    
    def verify_otp(self, otp_input):
        """Verify OTP with rate limiting"""
        self.attempts += 1
        db.session.commit()
        
        if not self.is_valid():
            return False
        
        return self.otp == otp_input

# Keep old models for backwards compatibility
class PasswordResetToken(db.Model):
    __tablename__ = 'password_reset_tokens'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    token = db.Column(db.String(100), nullable=False, unique=True)
    expires_at = db.Column(db.DateTime, nullable=False)
    used = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref='password_reset_tokens')
    
    def is_expired(self):
        return datetime.utcnow() > self.expires_at
    
    def is_valid(self):
        return not self.used and not self.is_expired()

class EmailVerificationToken(db.Model):
    __tablename__ = 'email_verification_tokens'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    token = db.Column(db.String(100), nullable=False, unique=True)
    expires_at = db.Column(db.DateTime, nullable=False)
    used = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref='email_verification_tokens')
    
    def is_expired(self):
        return datetime.utcnow() > self.expires_at
    
    def is_valid(self):
        return not self.used and not self.is_expired()