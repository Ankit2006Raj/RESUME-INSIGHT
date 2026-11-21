"""
Enhanced Email Service with Professional Responsive Templates
Supports: OTP verification, Password reset, Welcome, Analysis reports, etc.
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
import random
import logging
import threading
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def generate_otp(length=6):
    """Generate a random 6-digit OTP"""
    return ''.join([str(random.randint(0, 9)) for _ in range(length)])

def get_smtp_config():
    """Get SMTP configuration from environment"""
    return {
        'host': os.getenv('SMTP_HOST', 'smtp.gmail.com'),
        'port': int(os.getenv('SMTP_PORT', 587)),
        'username': os.getenv('SMTP_USERNAME'),
        'password': os.getenv('SMTP_PASSWORD'),
        'from_email': os.getenv('SMTP_FROM_EMAIL', os.getenv('SMTP_USERNAME')),
        'from_name': os.getenv('SMTP_FROM_NAME', 'ResumeInsight Team')
    }

def _send_email_worker(to_email, subject, html_content, text_content, config):
    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = f"{config['from_name']} <{config['from_email']}>"
        msg['To'] = to_email
        
        if text_content:
            msg.attach(MIMEText(text_content, 'plain', 'utf-8'))
        msg.attach(MIMEText(html_content, 'html', 'utf-8'))
        
        with smtplib.SMTP(config['host'], config['port'], timeout=4) as server:
            server.starttls()
            server.login(config['username'], config['password'])
            server.send_message(msg)
        
        logger.info(f"Email sent successfully to {to_email}: {subject}")
    except Exception as e:
        logger.error(f"Email delivery error to {to_email}: {str(e)}")

def send_email(to_email, subject, html_content, text_content=None, async_send=True):
    """Send email with HTML and plain text versions. Non-blocking by default for high speed."""
    try:
        config = get_smtp_config()
        if not config['username'] or not config['password']:
            print(f"\n📧 EMAIL (SMTP not configured)\nTo: {to_email}\nSubject: {subject}\n{text_content}\n")
            return True
        
        if async_send:
            t = threading.Thread(
                target=_send_email_worker, 
                args=(to_email, subject, html_content, text_content, config),
                daemon=True
            )
            t.start()
            return True
        else:
            _send_email_worker(to_email, subject, html_content, text_content, config)
            return True
    except Exception as e:
        logger.error(f"Email dispatch error: {str(e)}")
        return False


# ============================================================================
# EMAIL TEMPLATE STYLES (Responsive & Modern)
# ============================================================================

def get_base_template(title, content):
    """Base responsive email template matching project design"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <title>{title}</title>
    <!--[if mso]>
    <style type="text/css">
        body, table, td {{font-family: Arial, Helvetica, sans-serif !important;}}
    </style>
    <![endif]-->
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ 
            font-family: 'Poppins', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; 
            background: #FAF8F5; 
            padding: 20px; 
            line-height: 1.6;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }}
        .email-wrapper {{ 
            max-width: 600px; 
            margin: 0 auto; 
            background: rgba(255, 255, 255, 0.95); 
            border-radius: 24px; 
            overflow: hidden; 
            box-shadow: 0 20px 60px -15px rgba(15, 23, 42, 0.15), 0 0 0 1px rgba(226, 232, 240, 0.8);
            backdrop-filter: blur(20px);
        }}
        .header {{ 
            background: linear-gradient(135deg, #1E293B 0%, #334155 100%); 
            padding: 48px 40px; 
            text-align: center; 
            position: relative;
            overflow: hidden;
        }}
        .header::before {{
            content: '';
            position: absolute;
            top: -50%;
            right: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(245, 158, 11, 0.15) 0%, transparent 70%);
            animation: pulse 4s ease-in-out infinite;
        }}
        @keyframes pulse {{
            0%, 100% {{ transform: scale(1); opacity: 0.5; }}
            50% {{ transform: scale(1.1); opacity: 0.8; }}
        }}
        .header h1 {{ 
            color: #ffffff; 
            font-size: 32px; 
            font-weight: 800; 
            margin: 0;
            letter-spacing: -0.5px;
            position: relative;
            z-index: 1;
        }}
        .header p {{ 
            color: rgba(255, 255, 255, 0.85); 
            font-size: 15px; 
            margin-top: 12px;
            font-weight: 400;
            position: relative;
            z-index: 1;
        }}
        .logo-emoji {{
            font-size: 48px;
            display: inline-block;
            margin-bottom: 12px;
            animation: float 3s ease-in-out infinite;
        }}
        @keyframes float {{
            0%, 100% {{ transform: translateY(0px); }}
            50% {{ transform: translateY(-10px); }}
        }}
        .content {{ 
            padding: 48px 40px; 
            color: #334155; 
            line-height: 1.7;
            background: #ffffff;
        }}
        .content h2 {{ 
            color: #0F172A; 
            font-size: 26px; 
            margin-bottom: 20px; 
            font-weight: 700;
            letter-spacing: -0.5px;
        }}
        .content h3 {{ 
            color: #1E293B; 
            font-size: 18px; 
            margin: 24px 0 16px 0; 
            font-weight: 600;
        }}
        .content p {{ 
            margin-bottom: 16px; 
            font-size: 15px; 
            color: #475569;
        }}
        .divider {{
            width: 60px;
            height: 4px;
            background: linear-gradient(90deg, #F59E0B, #F59E0B, transparent);
            border-radius: 2px;
            margin: 24px 0;
        }}
        .footer {{ 
            background: #F8FAFC; 
            padding: 36px 40px; 
            text-align: center; 
            color: #64748B; 
            font-size: 13px;
            border-top: 1px solid #E2E8F0;
        }}
        .footer a {{ 
            color: #F59E0B; 
            text-decoration: none; 
            font-weight: 600;
            transition: color 0.2s;
        }}
        .footer a:hover {{ 
            color: #D97706; 
        }}
        .btn {{ 
            display: inline-block; 
            padding: 16px 40px; 
            background: linear-gradient(135deg, #1E293B 0%, #334155 100%); 
            color: #ffffff !important; 
            text-decoration: none; 
            border-radius: 999px; 
            font-weight: 700; 
            font-size: 16px;
            box-shadow: 0 8px 20px -8px rgba(15, 23, 42, 0.3);
            transition: all 0.3s;
            text-align: center;
        }}
        .btn:hover {{
            transform: translateY(-2px);
            box-shadow: 0 12px 28px -8px rgba(15, 23, 42, 0.4);
        }}
        .otp-box {{
            background: linear-gradient(135deg, #1E293B 0%, #334155 100%);
            padding: 36px 40px;
            border-radius: 16px;
            text-align: center;
            box-shadow: 0 10px 30px -10px rgba(15, 23, 42, 0.3);
        }}
        .otp-code {{
            font-size: 56px;
            font-weight: 800;
            color: #F59E0B;
            letter-spacing: 12px;
            font-family: 'Courier New', monospace;
            word-break: break-all;
            line-height: 1.1;
        }}
        .otp-label {{
            margin-top: 12px;
        }}
        @media only screen and (max-width: 600px) {{
            body {{ padding: 10px; }}
            .email-wrapper {{ 
                border-radius: 16px; 
            }}
            .header {{ padding: 36px 24px; }}
            .header h1 {{ font-size: 26px; }}
            .logo-emoji {{ font-size: 40px; }}
            .content {{ padding: 32px 24px; }}
            .content h2 {{ font-size: 22px; }}
            .footer {{ padding: 28px 24px; }}
            .btn {{ 
                padding: 14px 32px; 
                font-size: 15px;
                display: block;
            }}
            .otp-box {{
                padding: 20px 16px;
                border-radius: 12px;
            }}
            .otp-code {{
                font-size: 38px;
                letter-spacing: 6px;
                line-height: 1;
            }}
            .otp-label {{
                font-size: 13px;
                margin-top: 10px;
            }}
        }}
        @media only screen and (max-width: 480px) {{
            .header {{ padding: 30px 20px; }}
            .header h1 {{ font-size: 24px; }}
            .content {{ padding: 28px 20px; }}
            .content h2 {{ font-size: 20px; }}
            .btn {{ padding: 12px 28px; font-size: 14px; }}
            .otp-box {{
                padding: 18px 12px;
                border-radius: 10px;
            }}
            .otp-code {{
                font-size: 34px;
                letter-spacing: 5px;
            }}
            .otp-label {{
                font-size: 12px;
                margin-top: 8px;
            }}
        }}
        @media only screen and (max-width: 375px) {{
            .otp-box {{
                padding: 16px 10px;
            }}
            .otp-code {{
                font-size: 30px;
                letter-spacing: 4px;
            }}
        }}
    </style>
</head>
<body>
    <div class="email-wrapper">
        <div class="header">
            <div class="logo-emoji">🎯</div>
            <h1>ResumeInsight</h1>
            <p>AI-Powered Career Intelligence Platform</p>
        </div>
        {content}
        <div class="footer">
            <p style="font-weight: 600; color: #1E293B; margin-bottom: 8px;">ResumeInsight</p>
            <p style="margin-bottom: 16px; color: #64748B;">Elevate Your Career with AI</p>
            <p style="margin-bottom: 16px;">
                Need help? <a href="mailto:support@resumeinsight.com">Contact Support</a>
            </p>
            <p style="color: #94A3B8; font-size: 12px;">
                © 2026 ResumeInsight. All rights reserved.
            </p>
        </div>
    </div>
</body>
</html>"""


# ============================================================================
# OTP VERIFICATION EMAIL
# ============================================================================

def send_verification_otp(email, name, otp):
    """Send OTP for email verification"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    
    content = f"""
    <div class="content">
        <h2>Hello {name}! 👋</h2>
        <div class="divider"></div>
        <p>Thank you for registering with ResumeInsight. To complete your registration, please verify your email address using the code below:</p>
        
        <table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin: 32px 0;">
            <tr>
                <td align="center">
                    <table cellpadding="0" cellspacing="0" border="0" class="otp-box" style="background: linear-gradient(135deg, #1E293B 0%, #334155 100%); padding: 36px 40px; border-radius: 16px; box-shadow: 0 10px 30px -10px rgba(15, 23, 42, 0.3); max-width: 100%;">
                        <tr>
                            <td align="center">
                                <div class="otp-code" style="font-size: 56px; font-weight: 800; color: #F59E0B; letter-spacing: 12px; font-family: 'Courier New', monospace; word-break: break-all; line-height: 1.2;">
                                    {otp}
                                </div>
                                <p style="color: rgba(255, 255, 255, 0.85); margin-top: 16px; font-size: 15px; font-weight: 500;">Your Verification Code</p>
                            </td>
                        </tr>
                    </table>
                </td>
            </tr>
        </table>
        
        <div style="background: #FEF3C7; border-left: 4px solid #F59E0B; padding: 18px 20px; border-radius: 12px; margin: 24px 0;">
            <p style="margin: 0; color: #92400E; font-size: 14px; line-height: 1.6;">
                <strong style="font-weight: 700;">⚠️ Important:</strong> This code expires in <strong style="font-weight: 700;">10 minutes</strong>. Never share this code with anyone.
            </p>
        </div>
        
        <p style="margin-top: 24px;">If you didn't request this code, please ignore this email or <a href="{base_url}/contact" style="color: #F59E0B; text-decoration: none; font-weight: 600;">contact our support team</a>.</p>
        
        <div style="margin-top: 32px; padding-top: 24px; border-top: 1px solid #E2E8F0;">
            <p style="font-size: 13px; color: #64748B; text-align: center;">
                Having trouble? Visit our <a href="{base_url}/help" style="color: #F59E0B; text-decoration: none; font-weight: 600;">Help Center</a>
            </p>
        </div>
    </div>
    """
    
    html = get_base_template("Verify Your Email", content)
    text = f"Hello {name}!\n\nYour ResumeInsight verification code: {otp}\n\nThis code expires in 10 minutes.\n\nResumeInsight Team"
    
    return send_email(email, "🔐 Verify Your ResumeInsight Account", html, text)


# ============================================================================
# PASSWORD RESET EMAIL
# ============================================================================

def send_password_reset_otp(email, name, otp):
    """Send OTP for password reset"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    
    content = f"""
    <div class="content">
        <h2>Password Reset Request</h2>
        <div class="divider"></div>
        <p>Hello {name},</p>
        <p>We received a request to reset your password for your ResumeInsight account. Use the code below to proceed:</p>
        
        <table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin: 32px 0;">
            <tr>
                <td align="center">
                    <table cellpadding="0" cellspacing="0" border="0" class="otp-box" style="background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%); padding: 36px 40px; border-radius: 16px; box-shadow: 0 10px 30px -10px rgba(239, 68, 68, 0.3); max-width: 100%;">
                        <tr>
                            <td align="center">
                                <div class="otp-code" style="font-size: 56px; font-weight: 800; color: #ffffff; letter-spacing: 12px; font-family: 'Courier New', monospace; word-break: break-all; line-height: 1.2;">
                                    {otp}
                                </div>
                                <p style="color: rgba(255, 255, 255, 0.9); margin-top: 16px; font-size: 15px; font-weight: 500;">Password Reset Code</p>
                            </td>
                        </tr>
                    </table>
                </td>
            </tr>
        </table>
        
        <div style="background: #FEE2E2; border-left: 4px solid #DC2626; padding: 18px 20px; border-radius: 12px; margin: 24px 0;">
            <p style="margin: 0; color: #991B1B; font-size: 14px; line-height: 1.6;">
                <strong style="font-weight: 700;">🔒 Security Notice:</strong> This code expires in <strong style="font-weight: 700;">10 minutes</strong>. If you didn't request a password reset, please secure your account immediately.
            </p>
        </div>
        
        <div style="background: #F8FAFC; padding: 22px; border-radius: 12px; margin: 24px 0; border: 1px solid #E2E8F0;">
            <h3 style="color: #1E293B; font-size: 16px; margin: 0 0 14px 0; font-weight: 600;">Security Tips:</h3>
            <ul style="margin: 0; padding-left: 20px; color: #64748B; font-size: 14px; line-height: 1.8;">
                <li style="margin-bottom: 8px;">Use a strong, unique password</li>
                <li style="margin-bottom: 8px;">Enable two-factor authentication (coming soon)</li>
                <li style="margin-bottom: 0;">Never share your password with anyone</li>
            </ul>
        </div>
        
        <p style="margin-top: 24px;">If you didn't request this, please <a href="{base_url}/contact" style="color: #EF4444; text-decoration: none; font-weight: 600;">contact support immediately</a>.</p>
    </div>
    """
    
    html = get_base_template("Reset Your Password", content)
    text = f"Hello {name},\n\nYour password reset code: {otp}\n\nThis code expires in 10 minutes.\n\nIf you didn't request this, please contact support.\n\nResumeInsight Team"
    
    return send_email(email, "🔐 Reset Your ResumeInsight Password", html, text)


# ============================================================================
# WELCOME EMAIL
# ============================================================================

def send_welcome_email(email, name):
    """Send welcome email after successful verification"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    
    content = f"""
    <div class="content">
        <h2>Welcome to ResumeInsight, {name}! 🎉</h2>
        <p>Your email has been successfully verified. We're excited to have you join thousands of professionals who are advancing their careers with AI-powered insights.</p>
        
        <div style="background: linear-gradient(135deg, #10b981 0%, #059669 100%); padding: 30px; border-radius: 12px; text-align: center; margin: 30px 0; color: white;">
            <div style="font-size: 48px; margin-bottom: 12px;">✓</div>
            <h3 style="color: white; margin: 0; font-size: 20px;">Account Activated!</h3>
            <p style="color: rgba(255,255,255,0.9); margin-top: 8px; font-size: 14px;">You're all set to get started</p>
        </div>
        
        <h3 style="color: #1e293b; font-size: 18px; margin-top: 30px; margin-bottom: 16px;">🚀 Get Started in 3 Easy Steps:</h3>
        
        <div style="margin-bottom: 16px; padding: 16px; background: #f8fafc; border-left: 4px solid #667eea; border-radius: 8px;">
            <h4 style="color: #1e293b; font-size: 16px; margin: 0 0 8px 0;">1. Upload Your Resume</h4>
            <p style="margin: 0; color: #64748b; font-size: 14px;">Support for PDF, DOCX, and TXT formats</p>
        </div>
        
        <div style="margin-bottom: 16px; padding: 16px; background: #f8fafc; border-left: 4px solid #667eea; border-radius: 8px;">
            <h4 style="color: #1e293b; font-size: 16px; margin: 0 0 8px 0;">2. Add Job Description</h4>
            <p style="margin: 0; color: #64748b; font-size: 14px;">Paste any job posting you're interested in</p>
        </div>
        
        <div style="margin-bottom: 16px; padding: 16px; background: #f8fafc; border-left: 4px solid #667eea; border-radius: 8px;">
            <h4 style="color: #1e293b; font-size: 16px; margin: 0 0 8px 0;">3. Get AI Analysis</h4>
            <p style="margin: 0; color: #64748b; font-size: 14px;">Receive detailed insights and improvement suggestions</p>
        </div>
        
        <div style="text-align: center; margin: 40px 0;">
            <a href="{base_url}/upload" style="display: inline-block; padding: 16px 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; text-decoration: none; border-radius: 8px; font-weight: 600; font-size: 16px;">
                Go to Dashboard →
            </a>
        </div>
        
        <div style="background: #eff6ff; padding: 20px; border-radius: 8px; margin: 30px 0;">
            <h3 style="color: #1e40af; font-size: 16px; margin: 0 0 12px 0;">✨ Premium Features Available:</h3>
            <ul style="margin: 0; padding-left: 20px; color: #1e40af; font-size: 14px;">
                <li style="margin-bottom: 6px;">AI-powered resume enhancement suggestions</li>
                <li style="margin-bottom: 6px;">Personalized cover letter generation</li>
                <li style="margin-bottom: 6px;">Mock interview question preparation</li>
                <li style="margin-bottom: 6px;">ATS compatibility scoring</li>
                <li>Career roadmap planning</li>
            </ul>
        </div>
        
        <p style="color: #64748b; font-size: 14px; margin-top: 30px;">
            Have questions? Check out our <a href="{base_url}/help" style="color: #667eea; text-decoration: none;">Help Center</a> or reply to this email.
        </p>
    </div>
    """
    
    html = get_base_template("Welcome to ResumeInsight!", content)
    text = f"Welcome {name}!\n\nYour ResumeInsight account is now active!\n\nGet started:\n1. Upload your resume\n2. Add job description\n3. Get AI analysis\n\nDashboard: {base_url}/upload\n\nResumeInsight Team"
    
    return send_email(email, "🎉 Welcome to ResumeInsight - Let's Get Started!", html, text)


# ============================================================================
# ANALYSIS COMPLETE EMAIL
# ============================================================================

def send_analysis_complete_email(email, name, overall_score, matched_skills_count, report_url=None):
    """Send email when resume analysis is complete"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    report_link = report_url or f"{base_url}/reports"
    
    # Determine score color and message
    if overall_score >= 80:
        score_color = "#10b981"
        score_message = "Excellent Match!"
        score_emoji = "🎉"
    elif overall_score >= 60:
        score_color = "#f59e0b"
        score_message = "Good Potential"
        score_emoji = "👍"
    else:
        score_color = "#ef4444"
        score_message = "Needs Improvement"
        score_emoji = "📈"
    
    content = f"""
    <div class="content">
        <h2>Your Resume Analysis is Ready! {score_emoji}</h2>
        <p>Hello {name},</p>
        <p>Great news! We've completed the AI-powered analysis of your resume. Here's a quick summary:</p>
        
        <div style="background: linear-gradient(135deg, {score_color} 0%, {score_color}dd 100%); padding: 30px; border-radius: 12px; text-align: center; margin: 30px 0; color: white;">
            <div style="font-size: 64px; font-weight: 800; line-height: 1;">
                {overall_score}<span style="font-size: 32px;">%</span>
            </div>
            <p style="color: rgba(255,255,255,0.95); margin-top: 12px; font-size: 18px; font-weight: 600;">{score_message}</p>
            <p style="color: rgba(255,255,255,0.8); margin-top: 8px; font-size: 14px;">Overall Match Score</p>
        </div>
        
        <div style="background: #f8fafc; padding: 20px; border-radius: 8px; margin: 20px 0;">
            <h3 style="color: #1e293b; font-size: 16px; margin: 0 0 16px 0;">📊 Analysis Highlights:</h3>
            <div style="display: table; width: 100%;">
                <div style="display: table-row;">
                    <div style="display: table-cell; padding: 8px; border-bottom: 1px solid #e2e8f0;">
                        <span style="color: #64748b; font-size: 14px;">Matched Skills:</span>
                    </div>
                    <div style="display: table-cell; padding: 8px; border-bottom: 1px solid #e2e8f0; text-align: right;">
                        <span style="color: #1e293b; font-weight: 600; font-size: 14px;">{matched_skills_count} skills</span>
                    </div>
                </div>
            </div>
        </div>
        
        <div style="text-align: center; margin: 40px 0;">
            <a href="{report_link}" style="display: inline-block; padding: 16px 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; text-decoration: none; border-radius: 8px; font-weight: 600; font-size: 16px;">
                View Full Report →
            </a>
        </div>
        
        <div style="background: #eff6ff; border-left: 4px solid #3b82f6; padding: 16px; border-radius: 8px; margin: 20px 0;">
            <h4 style="color: #1e40af; font-size: 15px; margin: 0 0 8px 0;">💡 What's Included:</h4>
            <ul style="margin: 0; padding-left: 20px; color: #1e40af; font-size: 13px;">
                <li style="margin-bottom: 4px;">Detailed skill gap analysis</li>
                <li style="margin-bottom: 4px;">ATS optimization suggestions</li>
                <li style="margin-bottom: 4px;">Personalized improvement tips</li>
                <li>Interview preparation guidance</li>
            </ul>
        </div>
        
        <p style="color: #64748b; font-size: 14px; margin-top: 30px;">
            Want to improve your score? Try our AI-powered resume enhancement tool!
        </p>
    </div>
    """
    
    html = get_base_template("Your Resume Analysis is Ready", content)
    text = f"Hello {name},\n\nYour resume analysis is complete!\n\nOverall Score: {overall_score}%\nMatched Skills: {matched_skills_count}\n\nView full report: {report_link}\n\nResumeInsight Team"
    
    return send_email(email, f"✨ Your Resume Analysis is Ready - {overall_score}% Match", html, text)


# ============================================================================
# PASSWORD CHANGED CONFIRMATION EMAIL
# ============================================================================

def send_password_changed_email(email, name):
    """Send confirmation email after password change"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    
    content = f"""
    <div class="content">
        <h2>Password Successfully Changed</h2>
        <p>Hello {name},</p>
        <p>This is to confirm that your ResumeInsight account password was successfully changed.</p>
        
        <div style="background: #d1fae5; border-left: 4px solid #10b981; padding: 20px; border-radius: 8px; margin: 25px 0;">
            <div style="display: flex; align-items: center;">
                <div style="font-size: 32px; margin-right: 15px;">✓</div>
                <div>
                    <h3 style="color: #065f46; font-size: 16px; margin: 0 0 8px 0;">Password Updated</h3>
                    <p style="margin: 0; color: #047857; font-size: 14px;">Your account is now secured with your new password.</p>
                </div>
            </div>
        </div>
        
        <div style="background: #fee2e2; border-left: 4px solid #dc2626; padding: 16px; border-radius: 8px; margin: 20px 0;">
            <p style="margin: 0; color: #991b1b; font-size: 14px;">
                <strong>⚠️ Didn't make this change?</strong><br>
                If you didn't change your password, please secure your account immediately by contacting our support team.
            </p>
        </div>
        
        <div style="text-align: center; margin: 30px 0;">
            <a href="{base_url}/login" style="display: inline-block; padding: 14px 32px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; text-decoration: none; border-radius: 8px; font-weight: 600; font-size: 15px;">
                Sign In Now →
            </a>
        </div>
        
        <div style="background: #f8fafc; padding: 16px; border-radius: 8px; margin: 20px 0;">
            <h3 style="color: #1e293b; font-size: 15px; margin: 0 0 10px 0;">🔒 Security Best Practices:</h3>
            <ul style="margin: 0; padding-left: 20px; color: #64748b; font-size: 13px;">
                <li style="margin-bottom: 6px;">Use a unique password for ResumeInsight</li>
                <li style="margin-bottom: 6px;">Update your password regularly</li>
                <li style="margin-bottom: 6px;">Never share your password with anyone</li>
                <li>Be cautious of phishing attempts</li>
            </ul>
        </div>
    </div>
    """
    
    html = get_base_template("Password Changed Successfully", content)
    text = f"Hello {name},\n\nYour ResumeInsight password was successfully changed.\n\nIf you didn't make this change, please contact support immediately.\n\nSign in: {base_url}/login\n\nResumeInsight Team"
    
    return send_email(email, "🔒 Your Password Has Been Changed", html, text)


# ============================================================================
# WEEKLY RESUME TIPS EMAIL
# ============================================================================

def send_weekly_tips_email(email, name, tip_of_week):
    """Send weekly resume improvement tips"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    
    content = f"""
    <div class="content">
        <h2>📚 Your Weekly Resume Tip</h2>
        <p>Hello {name},</p>
        <p>Here's your personalized career tip for this week to help you stand out from the competition:</p>
        
        <div style="background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 100%); padding: 30px; border-radius: 12px; margin: 30px 0; color: white;">
            <div style="font-size: 36px; margin-bottom: 16px;">💡</div>
            <h3 style="color: white; font-size: 18px; margin: 0 0 12px 0;">Tip of the Week</h3>
            <p style="color: rgba(255,255,255,0.95); font-size: 15px; line-height: 1.6; margin: 0;">
                {tip_of_week}
            </p>
        </div>
        
        <h3 style="color: #1e293b; font-size: 17px; margin: 25px 0 15px 0;">✨ This Week's Actions:</h3>
        
        <div style="margin-bottom: 12px; padding: 14px; background: #eff6ff; border-left: 4px solid #3b82f6; border-radius: 8px;">
            <p style="margin: 0; color: #1e40af; font-size: 14px;"><strong>1.</strong> Review your resume for outdated skills</p>
        </div>
        
        <div style="margin-bottom: 12px; padding: 14px; background: #f0fdf4; border-left: 4px solid #10b981; border-radius: 8px;">
            <p style="margin: 0; color: #065f46; font-size: 14px;"><strong>2.</strong> Update your LinkedIn profile to match</p>
        </div>
        
        <div style="margin-bottom: 12px; padding: 14px; background: #fef3c7; border-left: 4px solid #f59e0b; border-radius: 8px;">
            <p style="margin: 0; color: #92400e; font-size: 14px;"><strong>3.</strong> Practice your elevator pitch</p>
        </div>
        
        <div style="text-align: center; margin: 35px 0;">
            <a href="{base_url}/upload" style="display: inline-block; padding: 14px 32px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; text-decoration: none; border-radius: 8px; font-weight: 600; font-size: 15px;">
                Analyze My Resume →
            </a>
        </div>
        
        <div style="background: #f8fafc; padding: 18px; border-radius: 8px; margin: 25px 0;">
            <h4 style="color: #1e293b; font-size: 15px; margin: 0 0 10px 0;">📊 Did You Know?</h4>
            <p style="margin: 0; color: #64748b; font-size: 13px; line-height: 1.6;">
                Recruiters spend an average of <strong>6 seconds</strong> reviewing a resume. Make every second count with optimized content and clear formatting!
            </p>
        </div>
    </div>
    """
    
    html = get_base_template("Your Weekly Resume Tip", content)
    text = f"Hello {name},\n\nYour Weekly Resume Tip:\n\n{tip_of_week}\n\nThis week's actions:\n1. Review resume for outdated skills\n2. Update LinkedIn profile\n3. Practice elevator pitch\n\nAnalyze your resume: {base_url}/upload\n\nResumeInsight Team"
    
    return send_email(email, "📚 Your Weekly Career Tip from ResumeInsight", html, text)


# ============================================================================
# ACCOUNT ACTIVITY ALERT EMAIL
# ============================================================================

def send_login_alert_email(email, name, ip_address, location, device):
    """Send alert for new login from unknown device"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    
    content = f"""
    <div class="content">
        <h2>🔐 New Login Detected</h2>
        <p>Hello {name},</p>
        <p>We detected a new login to your ResumeInsight account. If this was you, you can safely ignore this email.</p>
        
        <div style="background: #fffbeb; border: 2px solid #fbbf24; padding: 20px; border-radius: 8px; margin: 25px 0;">
            <h3 style="color: #92400e; font-size: 16px; margin: 0 0 15px 0;">📍 Login Details:</h3>
            <table style="width: 100%; border-collapse: collapse;">
                <tr>
                    <td style="padding: 8px 0; color: #78716c; font-size: 14px; width: 30%;">Time:</td>
                    <td style="padding: 8px 0; color: #1c1917; font-size: 14px; font-weight: 600;">Just now</td>
                </tr>
                <tr>
                    <td style="padding: 8px 0; color: #78716c; font-size: 14px;">Location:</td>
                    <td style="padding: 8px 0; color: #1c1917; font-size: 14px; font-weight: 600;">{location}</td>
                </tr>
                <tr>
                    <td style="padding: 8px 0; color: #78716c; font-size: 14px;">IP Address:</td>
                    <td style="padding: 8px 0; color: #1c1917; font-size: 14px; font-weight: 600;">{ip_address}</td>
                </tr>
                <tr>
                    <td style="padding: 8px 0; color: #78716c; font-size: 14px;">Device:</td>
                    <td style="padding: 8px 0; color: #1c1917; font-size: 14px; font-weight: 600;">{device}</td>
                </tr>
            </table>
        </div>
        
        <div style="background: #fee2e2; border-left: 4px solid #dc2626; padding: 18px; border-radius: 8px; margin: 25px 0;">
            <h3 style="color: #991b1b; font-size: 15px; margin: 0 0 10px 0;">⚠️ Wasn't you?</h3>
            <p style="margin: 0 0 12px 0; color: #991b1b; font-size: 14px;">
                If you didn't log in from this device, your account may be compromised. Take action immediately:
            </p>
            <ol style="margin: 0; padding-left: 20px; color: #991b1b; font-size: 13px;">
                <li style="margin-bottom: 6px;">Change your password immediately</li>
                <li style="margin-bottom: 6px;">Review recent account activity</li>
                <li>Contact our support team</li>
            </ol>
        </div>
        
        <div style="text-align: center; margin: 30px 0;">
            <a href="{base_url}/profile/security" style="display: inline-block; padding: 14px 32px; background: #dc2626; color: white; text-decoration: none; border-radius: 8px; font-weight: 600; font-size: 15px; margin-right: 10px;">
                Secure My Account
            </a>
            <a href="{base_url}/profile" style="display: inline-block; padding: 14px 32px; background: #64748b; color: white; text-decoration: none; border-radius: 8px; font-weight: 600; font-size: 15px;">
                View Activity
            </a>
        </div>
    </div>
    """
    
    html = get_base_template("New Login Detected", content)
    text = f"Hello {name},\n\nNew login detected:\n\nLocation: {location}\nIP: {ip_address}\nDevice: {device}\n\nIf this wasn't you, secure your account: {base_url}/profile/security\n\nResumeInsight Team"
    
    return send_email(email, "🔐 New Login to Your ResumeInsight Account", html, text)


# ============================================================================
# RESUME UPGRADE SUGGESTION EMAIL
# ============================================================================

def send_resume_upgrade_email(email, name, current_score, potential_score):
    """Send email suggesting resume improvements"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    improvement = potential_score - current_score
    
    content = f"""
    <div class="content">
        <h2>📈 Boost Your Resume Score!</h2>
        <p>Hello {name},</p>
        <p>We analyzed your resume and found opportunities to increase your match score by up to <strong>{improvement}%</strong>!</p>
        
        <div style="background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%); padding: 30px; border-radius: 12px; margin: 30px 0; color: white; text-align: center;">
            <div style="margin-bottom: 20px;">
                <div style="font-size: 48px; font-weight: 800;">{current_score}%</div>
                <p style="color: rgba(255,255,255,0.9); font-size: 14px; margin-top: 8px;">Current Score</p>
            </div>
            <div style="font-size: 32px; margin: 15px 0;">↓</div>
            <div>
                <div style="font-size: 56px; font-weight: 800; color: #fbbf24;">{potential_score}%</div>
                <p style="color: rgba(255,255,255,0.9); font-size: 14px; margin-top: 8px;">Potential Score</p>
            </div>
        </div>
        
        <h3 style="color: #1e293b; font-size: 17px; margin: 25px 0 15px 0;">🎯 Quick Wins to Improve:</h3>
        
        <div style="margin-bottom: 14px; padding: 16px; background: #f0fdf4; border-left: 4px solid #10b981; border-radius: 8px;">
            <h4 style="color: #065f46; font-size: 15px; margin: 0 0 6px 0;">✓ Add Missing Keywords</h4>
            <p style="margin: 0; color: #047857; font-size: 13px;">Include industry-specific terms from job descriptions</p>
        </div>
        
        <div style="margin-bottom: 14px; padding: 16px; background: #eff6ff; border-left: 4px solid #3b82f6; border-radius: 8px;">
            <h4 style="color: #1e40af; font-size: 15px; margin: 0 0 6px 0;">✓ Quantify Achievements</h4>
            <p style="margin: 0; color: #1e40af; font-size: 13px;">Add metrics and numbers to demonstrate impact</p>
        </div>
        
        <div style="margin-bottom: 14px; padding: 16px; background: #fef3c7; border-left: 4px solid #f59e0b; border-radius: 8px;">
            <h4 style="color: #92400e; font-size: 15px; margin: 0 0 6px 0;">✓ Optimize Formatting</h4>
            <p style="margin: 0; color: #92400e; font-size: 13px;">Ensure ATS compatibility with clean structure</p>
        </div>
        
        <div style="text-align: center; margin: 35px 0;">
            <a href="{base_url}/upload" style="display: inline-block; padding: 16px 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; text-decoration: none; border-radius: 8px; font-weight: 600; font-size: 16px;">
                Enhance My Resume →
            </a>
        </div>
        
        <div style="background: #f8fafc; padding: 18px; border-radius: 8px; margin: 25px 0;">
            <h4 style="color: #1e293b; font-size: 15px; margin: 0 0 10px 0;">💎 Premium Features:</h4>
            <ul style="margin: 0; padding-left: 20px; color: #64748b; font-size: 13px;">
                <li style="margin-bottom: 6px;">AI-powered content suggestions</li>
                <li style="margin-bottom: 6px;">Professional resume templates</li>
                <li style="margin-bottom: 6px;">Unlimited analyses</li>
                <li>Priority support</li>
            </ul>
        </div>
    </div>
    """
    
    html = get_base_template("Boost Your Resume Score", content)
    text = f"Hello {name},\n\nBoost your resume score from {current_score}% to {potential_score}%!\n\nQuick improvements:\n- Add missing keywords\n- Quantify achievements\n- Optimize formatting\n\nEnhance your resume: {base_url}/upload\n\nResumeInsight Team"
    
    return send_email(email, f"📈 Increase Your Resume Score by {improvement}%", html, text)


# ============================================================================
# CONTACT FORM RESPONSE EMAIL
# ============================================================================

def send_contact_response_email(email, name, ticket_id):
    """Send response to contact form submission"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    
    content = f"""
    <div class="content">
        <h2>We Received Your Message</h2>
        <p>Hello {name},</p>
        <p>Thank you for contacting ResumeInsight support. We've received your message and will get back to you as soon as possible.</p>
        
        <div style="background: #eff6ff; border: 2px solid #3b82f6; padding: 20px; border-radius: 8px; margin: 25px 0; text-align: center;">
            <p style="color: #64748b; font-size: 13px; margin: 0 0 8px 0;">Your Ticket ID</p>
            <div style="font-size: 28px; font-weight: 800; color: #1e40af; font-family: 'Courier New', monospace;">
                #{ticket_id}
            </div>
            <p style="color: #64748b; font-size: 12px; margin: 10px 0 0 0;">Save this for reference</p>
        </div>
        
        <h3 style="color: #1e293b; font-size: 16px; margin: 25px 0 15px 0;">⏱️ What Happens Next?</h3>
        
        <div style="background: #f8fafc; padding: 18px; border-radius: 8px; margin: 15px 0;">
            <div style="display: flex; align-items: start; margin-bottom: 15px;">
                <div style="flex-shrink: 0; width: 32px; height: 32px; background: #3b82f6; color: white; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 14px; margin-right: 12px;">1</div>
                <div>
                    <h4 style="color: #1e293b; font-size: 14px; margin: 0 0 4px 0;">Ticket Review</h4>
                    <p style="color: #64748b; font-size: 13px; margin: 0;">Our team will review your message within 24 hours</p>
                </div>
            </div>
            <div style="display: flex; align-items: start; margin-bottom: 15px;">
                <div style="flex-shrink: 0; width: 32px; height: 32px; background: #10b981; color: white; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 14px; margin-right: 12px;">2</div>
                <div>
                    <h4 style="color: #1e293b; font-size: 14px; margin: 0 0 4px 0;">Response</h4>
                    <p style="color: #64748b; font-size: 13px; margin: 0;">You'll receive a detailed response via email</p>
                </div>
            </div>
            <div style="display: flex; align-items: start;">
                <div style="flex-shrink: 0; width: 32px; height: 32px; background: #f59e0b; color: white; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 14px; margin-right: 12px;">3</div>
                <div>
                    <h4 style="color: #1e293b; font-size: 14px; margin: 0 0 4px 0;">Resolution</h4>
                    <p style="color: #64748b; font-size: 13px; margin: 0;">We'll work with you until your issue is resolved</p>
                </div>
            </div>
        </div>
        
        <div style="background: #fef3c7; border-left: 4px solid #f59e0b; padding: 16px; border-radius: 8px; margin: 25px 0;">
            <p style="margin: 0; color: #92400e; font-size: 13px;">
                <strong>💡 Tip:</strong> Check our <a href="{base_url}/help" style="color: #92400e; font-weight: 600;">Help Center</a> for instant answers to common questions.
            </p>
        </div>
        
        <p style="color: #64748b; font-size: 14px; margin-top: 25px;">
            Meanwhile, feel free to reply to this email if you have any additional information to add.
        </p>
    </div>
    """
    
    html = get_base_template("We Received Your Message", content)
    text = f"Hello {name},\n\nWe received your message!\n\nTicket ID: #{ticket_id}\n\nOur team will respond within 24 hours.\n\nReply to this email for additional info.\n\nResumeInsight Team"
    
    return send_email(email, f"✓ Support Ticket #{ticket_id} Received", html, text)


# ============================================================================
# SUBSCRIPTION/UPGRADE EMAILS
# ============================================================================

def send_subscription_confirmation_email(email, name, plan_name, features):
    """Send confirmation for subscription upgrade"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    
    features_html = ''.join([
        f'<li style="margin-bottom: 8px; color: #047857; font-size: 14px;">✓ {feature}</li>' 
        for feature in features
    ])
    
    content = f"""
    <div class="content">
        <h2>Welcome to {plan_name}! 🎉</h2>
        <p>Hello {name},</p>
        <p>Congratulations! Your subscription to <strong>{plan_name}</strong> is now active. You now have access to premium features designed to accelerate your career growth.</p>
        
        <div style="background: linear-gradient(135deg, #10b981 0%, #059669 100%); padding: 30px; border-radius: 12px; margin: 30px 0; color: white; text-align: center;">
            <div style="font-size: 48px; margin-bottom: 16px;">🚀</div>
            <h3 style="color: white; font-size: 22px; margin: 0 0 8px 0;">{plan_name}</h3>
            <p style="color: rgba(255,255,255,0.9); font-size: 15px; margin: 0;">Subscription Activated</p>
        </div>
        
        <h3 style="color: #1e293b; font-size: 17px; margin: 25px 0 15px 0;">✨ Your Premium Features:</h3>
        
        <div style="background: #f0fdf4; padding: 20px; border-radius: 8px; border: 2px solid #10b981;">
            <ul style="margin: 0; padding-left: 20px;">
                {features_html}
            </ul>
        </div>
        
        <div style="text-align: center; margin: 35px 0;">
            <a href="{base_url}/upload" style="display: inline-block; padding: 16px 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; text-decoration: none; border-radius: 8px; font-weight: 600; font-size: 16px;">
                Start Using Premium →
            </a>
        </div>
        
        <div style="background: #eff6ff; padding: 18px; border-radius: 8px; margin: 25px 0;">
            <h4 style="color: #1e40af; font-size: 15px; margin: 0 0 10px 0;">💎 Pro Tips:</h4>
            <ul style="margin: 0; padding-left: 20px; color: #1e40af; font-size: 13px;">
                <li style="margin-bottom: 6px;">Use AI enhancement for instant resume improvements</li>
                <li style="margin-bottom: 6px;">Generate customized cover letters for each application</li>
                <li>Track your progress with unlimited analyses</li>
            </ul>
        </div>
        
        <p style="color: #64748b; font-size: 14px; margin-top: 25px;">
            Manage your subscription anytime in your <a href="{base_url}/profile/billing" style="color: #667eea; text-decoration: none;">account settings</a>.
        </p>
    </div>
    """
    
    html = get_base_template(f"Welcome to {plan_name}", content)
    text = f"Hello {name},\n\nWelcome to {plan_name}!\n\nYour premium subscription is now active.\n\nStart using: {base_url}/upload\n\nManage subscription: {base_url}/profile/billing\n\nResumeInsight Team"
    
    return send_email(email, f"🎉 Welcome to {plan_name} - ResumeInsight", html, text)


# ============================================================================
# CONTACT FORM EMAIL (To Owner)
# ============================================================================

def send_contact_form_email(user_name, user_email, subject, category, message):
    """Send contact form submission to owner"""
    owner_email = os.getenv('OWNER_EMAIL', 'ankit9905163014@gmail.com')
    
    # Category emoji and color mapping
    category_info = {
        'general': {'emoji': '💬', 'color': '#3B82F6'},
        'technical': {'emoji': '🔧', 'color': '#8B5CF6'},
        'billing': {'emoji': '💳', 'color': '#10B981'},
        'feature': {'emoji': '✨', 'color': '#F59E0B'},
        'bug': {'emoji': '🐛', 'color': '#EF4444'},
        'feedback': {'emoji': '💡', 'color': '#06B6D4'}
    }
    
    cat_info = category_info.get(category, {'emoji': '📧', 'color': '#64748B'})
    
    content = f"""
    <div class="content">
        <h2>New Contact Form Submission {cat_info['emoji']}</h2>
        <div class="divider"></div>
        <p>You have received a new message through the ResumeInsight contact form.</p>
        
        <table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin: 32px 0;">
            <tr>
                <td>
                    <div style="background: linear-gradient(135deg, {cat_info['color']}15 0%, {cat_info['color']}05 100%); border-left: 4px solid {cat_info['color']}; padding: 24px; border-radius: 12px;">
                        <h3 style="color: #1E293B; font-size: 18px; margin: 0 0 16px 0; font-weight: 700;">{subject}</h3>
                        
                        <table style="width: 100%; margin-bottom: 20px;">
                            <tr>
                                <td style="padding: 8px 0; color: #64748B; font-size: 14px; width: 120px;">
                                    <strong>From:</strong>
                                </td>
                                <td style="padding: 8px 0; color: #1E293B; font-size: 14px; font-weight: 600;">
                                    {user_name}
                                </td>
                            </tr>
                            <tr>
                                <td style="padding: 8px 0; color: #64748B; font-size: 14px;">
                                    <strong>Email:</strong>
                                </td>
                                <td style="padding: 8px 0;">
                                    <a href="mailto:{user_email}" style="color: #F59E0B; text-decoration: none; font-weight: 600;">{user_email}</a>
                                </td>
                            </tr>
                            <tr>
                                <td style="padding: 8px 0; color: #64748B; font-size: 14px;">
                                    <strong>Category:</strong>
                                </td>
                                <td style="padding: 8px 0; color: #1E293B; font-size: 14px;">
                                    <span style="background: {cat_info['color']}20; color: {cat_info['color']}; padding: 4px 12px; border-radius: 6px; font-size: 13px; font-weight: 600;">
                                        {cat_info['emoji']} {category.title()}
                                    </span>
                                </td>
                            </tr>
                        </table>
                        
                        <div style="background: #FFFFFF; padding: 20px; border-radius: 8px; margin-top: 16px; border: 1px solid #E2E8F0;">
                            <p style="color: #64748B; font-size: 13px; font-weight: 600; margin: 0 0 8px 0; text-transform: uppercase; letter-spacing: 0.5px;">Message:</p>
                            <p style="color: #1E293B; font-size: 15px; line-height: 1.7; margin: 0; white-space: pre-wrap;">{message}</p>
                        </div>
                    </div>
                </td>
            </tr>
        </table>
        
        <div style="text-align: center; margin: 32px 0;">
            <a href="mailto:{user_email}?subject=Re: {subject}" style="display: inline-block; padding: 14px 32px; background: linear-gradient(135deg, #1E293B 0%, #334155 100%); color: white; text-decoration: none; border-radius: 999px; font-weight: 700; font-size: 15px; box-shadow: 0 8px 20px -8px rgba(15, 23, 42, 0.3);">
                Reply to {user_name} →
            </a>
        </div>
        
        <div style="background: #F8FAFC; padding: 16px; border-radius: 8px; margin: 24px 0; border: 1px solid #E2E8F0;">
            <p style="margin: 0; color: #64748B; font-size: 13px; text-align: center;">
                This message was sent via the ResumeInsight contact form at {datetime.now().strftime('%B %d, %Y at %I:%M %p')}
            </p>
        </div>
    </div>
    """
    
    html = get_base_template(f"Contact Form: {subject}", content)
    text = f"""New Contact Form Submission
    
From: {user_name}
Email: {user_email}
Category: {category.title()}
Subject: {subject}

Message:
{message}

Reply to: {user_email}
"""
    
    return send_email(owner_email, f"📧 Contact Form: {subject}", html, text)


# ============================================================================
# CONTACT CONFIRMATION EMAIL (To User)
# ============================================================================

def send_contact_confirmation_email(user_email, user_name, subject):
    """Send confirmation email to user after contact form submission"""
    base_url = os.getenv('APP_BASE_URL', 'http://127.0.0.1:5000')
    
    content = f"""
    <div class="content">
        <h2>Thanks for Contacting Us! 👋</h2>
        <div class="divider"></div>
        <p>Hello {user_name},</p>
        <p>We've received your message and wanted to let you know that we're on it!</p>
        
        <table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin: 32px 0;">
            <tr>
                <td align="center">
                    <div style="background: linear-gradient(135deg, #10B98115 0%, #10B98105 100%); border: 2px solid #10B981; padding: 28px; border-radius: 16px; max-width: 90%;">
                        <div style="font-size: 48px; margin-bottom: 12px;">✓</div>
                        <h3 style="color: #065F46; font-size: 18px; margin: 0 0 8px 0; font-weight: 700;">Message Received</h3>
                        <p style="color: #047857; margin: 0; font-size: 14px;">We'll respond within 24-48 hours</p>
                    </div>
                </td>
            </tr>
        </table>
        
        <div style="background: #F8FAFC; padding: 20px; border-radius: 12px; margin: 24px 0; border: 1px solid #E2E8F0;">
            <h3 style="color: #1E293B; font-size: 16px; margin: 0 0 12px 0; font-weight: 600;">Your Message Details:</h3>
            <p style="margin: 0 0 8px 0; color: #64748B; font-size: 14px;">
                <strong style="color: #1E293B;">Subject:</strong> {subject}
            </p>
            <p style="margin: 0; color: #64748B; font-size: 14px;">
                <strong style="color: #1E293B;">Submitted:</strong> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}
            </p>
        </div>
        
        <p style="margin-top: 24px;">In the meantime, you might find these resources helpful:</p>
        
        <div style="display: table; width: 100%; margin: 20px 0;">
            <div style="display: table-row;">
                <div style="display: table-cell; padding: 12px 16px; background: #EFF6FF; border-left: 3px solid #3B82F6; border-radius: 8px; margin-bottom: 12px;">
                    <a href="{base_url}/faq" style="color: #1E40AF; text-decoration: none; font-weight: 600; font-size: 14px;">📚 FAQ - Common Questions →</a>
                </div>
            </div>
        </div>
        
        <div style="display: table; width: 100%; margin: 12px 0;">
            <div style="display: table-row;">
                <div style="display: table-cell; padding: 12px 16px; background: #F0FDF4; border-left: 3px solid #10B981; border-radius: 8px; margin-bottom: 12px;">
                    <a href="{base_url}/help" style="color: #065F46; text-decoration: none; font-weight: 600; font-size: 14px;">❓ Help Center - Guides & Tutorials →</a>
                </div>
            </div>
        </div>
        
        <div style="display: table; width: 100%; margin: 12px 0;">
            <div style="display: table-row;">
                <div style="display: table-cell; padding: 12px 16px; background: #FEF3C7; border-left: 3px solid #F59E0B; border-radius: 8px;">
                    <a href="{base_url}/documentation" style="color: #92400E; text-decoration: none; font-weight: 600; font-size: 14px;">📖 Documentation - Full Platform Guide →</a>
                </div>
            </div>
        </div>
        
        <p style="margin-top: 32px; color: #64748B; font-size: 14px;">
            We appreciate you reaching out and look forward to helping you!
        </p>
    </div>
    """
    
    html = get_base_template("We've Received Your Message", content)
    text = f"""Hello {user_name},

Thanks for contacting ResumeInsight!

We've received your message about: {subject}

Our team will review your inquiry and respond within 24-48 hours.

In the meantime, check out:
- FAQ: {base_url}/faq
- Help Center: {base_url}/help
- Documentation: {base_url}/documentation

Best regards,
ResumeInsight Team
"""
    
    return send_email(user_email, "✓ We've Received Your Message - ResumeInsight", html, text)
