def send_verification_email(email, name, token):
    """Mock verification email sender that prints to console for testing"""
    verification_url = f"http://127.0.0.1:5000/verify-email/{token}"
    print("\n" + "="*80)
    print("📧 MOCK EMAIL: Account Verification Required")
    print(f"To: {name} <{email}>")
    print("-"*80)
    print(f"Hello {name},\n")
    print("Welcome to ResumeInsight! Please verify your email by clicking the link below:")
    print(verification_url)
    print("\nThank you for choosing ResumeInsight!")
    print("="*80 + "\n")
    return True

def send_password_reset_email(email, name, token):
    """Mock password reset email sender that prints to console for testing"""
    reset_url = f"http://127.0.0.1:5000/reset-password/{token}"
    print("\n" + "="*80)
    print("📧 MOCK EMAIL: Password Reset Request")
    print(f"To: {name} <{email}>")
    print("-"*80)
    print(f"Hello {name},\n")
    print("We received a request to reset your password. Please click the link below to set a new password:")
    print(reset_url)
    print("\nIf you did not make this request, you can safely ignore this email.")
    print("="*80 + "\n")
    return True
