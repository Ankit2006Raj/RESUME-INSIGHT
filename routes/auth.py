# Authentication Routes with OTP-based verification
from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash, session
from flask_login import login_user, logout_user, login_required, current_user
from models.user import User, PasswordResetOTP, EmailVerificationOTP
from utils.email import (
    generate_otp,
    send_verification_otp, 
    send_password_reset_otp,
    send_welcome_email
)
from utils.validators import validate_email, validate_password
from datetime import datetime, timedelta
from database import db
import logging

logger = logging.getLogger(__name__)
auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration with OTP verification"""
    if current_user.is_authenticated:
        return redirect(url_for('upload_page'))
    
    if request.method == 'GET':
        return render_template('register.html')
    
    try:
        data = request.get_json() if request.is_json else request.form
        
        required_fields = ['email', 'username', 'password', 'first_name', 'last_name']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field.replace("_", " ").title()} is required'}), 400
        
        email = data.get('email').lower().strip()
        username = data.get('username').strip()
        password = data.get('password')
        first_name = data.get('first_name').strip()
        last_name = data.get('last_name').strip()
        
        if not validate_email(email):
            return jsonify({'error': 'Invalid email format'}), 400
        
        password_validation = validate_password(password)
        if not password_validation['valid']:
            return jsonify({'error': password_validation['message']}), 400
        
        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already registered'}), 400
        
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already taken'}), 400
        
        user = User(
            email=email,
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        
        db.session.add(user)
        db.session.commit()
        
        # Generate OTP
        otp_code = generate_otp()
        otp_record = EmailVerificationOTP(
            user_id=user.id,
            otp=otp_code,
            expires_at=datetime.utcnow() + timedelta(minutes=10)
        )
        db.session.add(otp_record)
        db.session.commit()
        
        # Send OTP email
        email_sent = send_verification_otp(user.email, user.first_name, otp_code)
        
        logger.info(f"New user registered: {user.email}")
        
        return jsonify({
            'success': True,
            'message': 'Registration successful! Check your email for verification code.',
            'user_id': user.id,
            'email': user.email,
            'requires_otp': True
        }), 201
        
    except Exception as e:
        db.session.rollback()
        logger.error(f"Registration error: {str(e)}")
        return jsonify({'error': 'Registration failed. Please try again.'}), 500

@auth_bp.route('/verify-otp', methods=['GET', 'POST'])
def verify_otp():
    """Verify OTP for email verification"""
    if request.method == 'GET':
        # Show OTP verification page
        email = request.args.get('email', '')
        return render_template('verify_otp.html', email=email)
    
    try:
        data = request.get_json() if request.is_json else request.form
        
        email = data.get('email', '').lower().strip()
        otp = data.get('otp', '').strip()
        
        if not email or not otp:
            return jsonify({'error': 'Email and OTP are required'}), 400
        
        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        if user.is_verified:
            return jsonify({'error': 'Email already verified'}), 400
        
        # Get latest OTP
        otp_record = EmailVerificationOTP.query.filter_by(
            user_id=user.id,
            used=False
        ).order_by(EmailVerificationOTP.created_at.desc()).first()
        
        if not otp_record:
            return jsonify({'error': 'No verification code found. Please request a new one.'}), 404
        
        if not otp_record.is_valid():
            return jsonify({'error': 'Verification code expired or invalid. Please request a new one.'}), 400
        
        if not otp_record.verify_otp(otp):
            attempts_left = 5 - otp_record.attempts
            if attempts_left > 0:
                return jsonify({
                    'error': f'Invalid verification code. {attempts_left} attempts remaining.',
                    'attempts_left': attempts_left
                }), 400
            else:
                return jsonify({'error': 'Too many failed attempts. Please request a new code.'}), 429
        
        # Verify user
        user.is_verified = True
        otp_record.used = True
        db.session.commit()
        
        # Send welcome email
        send_welcome_email(user.email, user.first_name)
        
        logger.info(f"Email verified for user: {user.email}")
        
        return jsonify({
            'success': True,
            'message': 'Email verified successfully! You can now log in.'
        }), 200
        
    except Exception as e:
        logger.error(f"OTP verification error: {str(e)}")
        return jsonify({'error': 'Verification failed. Please try again.'}), 500

@auth_bp.route('/resend-otp', methods=['POST'])
def resend_otp():
    """Resend OTP for email verification"""
    try:
        data = request.get_json() if request.is_json else request.form
        email = data.get('email', '').lower().strip()
        
        if not email:
            return jsonify({'error': 'Email is required'}), 400
        
        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify({
                'success': True,
                'message': 'If account exists, verification code has been sent.'
            }), 200
        
        if user.is_verified:
            return jsonify({'error': 'Email already verified'}), 400
        
        # Invalidate old OTPs
        old_otps = EmailVerificationOTP.query.filter_by(user_id=user.id, used=False).all()
        for old_otp in old_otps:
            old_otp.used = True
        
        # Generate new OTP
        otp_code = generate_otp()
        otp_record = EmailVerificationOTP(
            user_id=user.id,
            otp=otp_code,
            expires_at=datetime.utcnow() + timedelta(minutes=10)
        )
        db.session.add(otp_record)
        db.session.commit()
        
        # Send OTP
        send_verification_otp(user.email, user.first_name, otp_code)
        
        logger.info(f"OTP resent to: {user.email}")
        
        return jsonify({
            'success': True,
            'message': 'Verification code sent. Please check your email.'
        }), 200
        
    except Exception as e:
        logger.error(f"Resend OTP error: {str(e)}")
        return jsonify({'error': 'Failed to resend code. Please try again.'}), 500

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if current_user.is_authenticated:
        return redirect(url_for('upload_page'))
    
    if request.method == 'GET':
        return render_template('login.html')
    
    try:
        data = request.get_json() if request.is_json else request.form
        
        email_or_username = data.get('email_or_username', '').strip()
        password = data.get('password', '')
        remember_me = data.get('remember_me', False)
        
        if not email_or_username or not password:
            return jsonify({'error': 'Email/username and password are required'}), 400
        
        user = User.query.filter(
            (User.email == email_or_username.lower()) | 
            (User.username == email_or_username)
        ).first()
        
        if not user or not user.check_password(password):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        if not user.is_active:
            return jsonify({'error': 'Account is deactivated'}), 401
        
        if not user.is_verified:
            return jsonify({
                'error': 'Please verify your email. Check your inbox for verification code.',
                'requires_verification': True,
                'email': user.email
            }), 403
        
        login_user(user, remember=remember_me)
        user.last_login = datetime.utcnow()
        db.session.commit()
        
        logger.info(f"User logged in: {user.email}")
        
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'user': user.to_dict(),
            'redirect_url': url_for('upload_page')
        }), 200
        
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        return jsonify({'error': 'Login failed. Please try again.'}), 500

@auth_bp.route('/logout')
@login_required
def logout():
    """User logout"""
    logger.info(f"User logged out: {current_user.email}")
    logout_user()
    flash('You have been logged out successfully.', 'success')
    return redirect(url_for('auth.login'))

@auth_bp.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    """Request password reset OTP"""
    if request.method == 'GET':
        return render_template('forgot_password.html')
    
    try:
        data = request.get_json() if request.is_json else request.form
        email = data.get('email', '').lower().strip()
        
        if not email:
            return jsonify({'error': 'Email is required'}), 400
        
        user = User.query.filter_by(email=email).first()
        
        if user:
            # Invalidate old OTPs
            old_otps = PasswordResetOTP.query.filter_by(user_id=user.id, used=False).all()
            for old_otp in old_otps:
                old_otp.used = True
            
            # Generate new OTP
            otp_code = generate_otp()
            otp_record = PasswordResetOTP(
                user_id=user.id,
                otp=otp_code,
                expires_at=datetime.utcnow() + timedelta(minutes=10)
            )
            db.session.add(otp_record)
            db.session.commit()
            
            # Send OTP
            send_password_reset_otp(user.email, user.first_name, otp_code)
            
            logger.info(f"Password reset OTP sent to: {user.email}")
        
        return jsonify({
            'success': True,
            'message': 'If account exists, password reset code has been sent to your email.'
        }), 200
        
    except Exception as e:
        logger.error(f"Forgot password error: {str(e)}")
        return jsonify({'error': 'Request failed. Please try again.'}), 500

@auth_bp.route('/verify-reset-otp', methods=['POST'])
def verify_reset_otp():
    """Verify OTP for password reset"""
    try:
        data = request.get_json() if request.is_json else request.form
        
        email = data.get('email', '').lower().strip()
        otp = data.get('otp', '').strip()
        
        if not email or not otp:
            return jsonify({'error': 'Email and OTP are required'}), 400
        
        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        otp_record = PasswordResetOTP.query.filter_by(
            user_id=user.id,
            used=False
        ).order_by(PasswordResetOTP.created_at.desc()).first()
        
        if not otp_record:
            return jsonify({'error': 'No reset code found. Please request a new one.'}), 404
        
        if not otp_record.is_valid():
            return jsonify({'error': 'Reset code expired. Please request a new one.'}), 400
        
        if not otp_record.verify_otp(otp):
            attempts_left = 5 - otp_record.attempts
            if attempts_left > 0:
                return jsonify({
                    'error': f'Invalid code. {attempts_left} attempts remaining.',
                    'attempts_left': attempts_left
                }), 400
            else:
                return jsonify({'error': 'Too many failed attempts. Please request a new code.'}), 429
        
        return jsonify({
            'success': True,
            'message': 'Code verified. You can now reset your password.',
            'otp_id': otp_record.id
        }), 200
        
    except Exception as e:
        logger.error(f"Verify reset OTP error: {str(e)}")
        return jsonify({'error': 'Verification failed. Please try again.'}), 500

@auth_bp.route('/reset-password', methods=['POST'])
def reset_password():
    """Reset password with verified OTP"""
    try:
        data = request.get_json() if request.is_json else request.form
        
        email = data.get('email', '').lower().strip()
        otp = data.get('otp', '').strip()
        new_password = data.get('password', '')
        confirm_password = data.get('confirm_password', '')
        
        if not all([email, otp, new_password, confirm_password]):
            return jsonify({'error': 'All fields are required'}), 400
        
        if new_password != confirm_password:
            return jsonify({'error': 'Passwords do not match'}), 400
        
        password_validation = validate_password(new_password)
        if not password_validation['valid']:
            return jsonify({'error': password_validation['message']}), 400
        
        user = User.query.filter_by(email=email).first()
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        otp_record = PasswordResetOTP.query.filter_by(
            user_id=user.id,
            otp=otp,
            used=False
        ).order_by(PasswordResetOTP.created_at.desc()).first()
        
        if not otp_record or not otp_record.is_valid():
            return jsonify({'error': 'Invalid or expired code'}), 400
        
        # Reset password
        user.set_password(new_password)
        otp_record.used = True
        db.session.commit()
        
        # Send password changed confirmation email
        from utils.email import send_password_changed_email
        send_password_changed_email(user.email, user.first_name)
        
        logger.info(f"Password reset successful for: {user.email}")
        
        return jsonify({
            'success': True,
            'message': 'Password reset successful! You can now log in.'
        }), 200
        
    except Exception as e:
        logger.error(f"Reset password error: {str(e)}")
        return jsonify({'error': 'Password reset failed. Please try again.'}), 500

@auth_bp.route('/profile')
@login_required
def profile():
    """User profile page"""
    return render_template('profile.html', user=current_user)

@auth_bp.route('/api/profile', methods=['GET', 'PUT'])
@login_required
def api_profile():
    """Get or update user profile"""
    if request.method == 'GET':
        return jsonify({
            'success': True,
            'user': current_user.to_dict()
        }), 200
    
    try:
        data = request.get_json()
        
        allowed_fields = [
            'first_name', 'last_name', 'job_title', 'industry', 
            'experience_level', 'location', 'phone', 'linkedin_url'
        ]
        
        for field in allowed_fields:
            if field in data:
                setattr(current_user, field, data[field])
        
        current_user.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Profile updated successfully',
            'user': current_user.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        logger.error(f"Profile update error: {str(e)}")
        return jsonify({'error': 'Profile update failed'}), 500


@auth_bp.route('/verify-otp-page')
def verify_otp_page():
    """OTP verification page"""
    return render_template('verify_otp.html')
