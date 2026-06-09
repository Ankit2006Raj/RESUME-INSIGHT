import re

def validate_email(email):
    """Simple regex email validator"""
    if not email:
        return False
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

def validate_password(password):
    """
    Validate password strength:
    - At least 8 characters long
    - Contains at least one uppercase letter
    - Contains at least one lowercase letter
    - Contains at least one digit
    - Contains at least one special character
    """
    if not password:
        return {'valid': False, 'message': 'Password is required'}
    
    if len(password) < 8:
        return {'valid': False, 'message': 'Password must be at least 8 characters long'}
        
    if not any(char.isupper() for char in password):
        return {'valid': False, 'message': 'Password must contain at least one uppercase letter'}
        
    if not any(char.islower() for char in password):
        return {'valid': False, 'message': 'Password must contain at least one lowercase letter'}
        
    if not any(char.isdigit() for char in password):
        return {'valid': False, 'message': 'Password must contain at least one number'}
        
    special_characters = r"[!@#$%^&*(),.?\":{}|<>]"
    if not any(char in special_characters for char in password):
        return {'valid': False, 'message': 'Password must contain at least one special character (!@#$%^&* etc.)'}
        
    return {'valid': True, 'message': 'Password is valid'}
