# 🚀 ResumeInsight - AI-Powered Resume Analysis Platform

<div align="center">
  <img src="static/logo.svg" alt="ResumeInsight Logo" width="200"/>
  
  **The most advanced AI-powered resume analysis and enhancement platform**
  
  [![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
  [![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com)
  [![ResumeInsight](https://img.shields.io/badge/Gemini-2.5%20Flash-purple.svg)](https://ai.google.dev)
  [![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
</div>

## ✨ Features

### 🎯 Core Analysis Features
- **AI-Powered Resume Analysis** - Comprehensive analysis using Google Gemini 2.5 Flash
- **Job Description Matching** - Smart matching against job requirements
- **ATS Score Calculation** - Applicant Tracking System compatibility scoring
- **Skill Gap Analysis** - Identify missing skills and strengths
- **Multi-language Support** - Analysis in English, Hindi, French, Spanish

### 🛠️ AI Tools Suite
- **Resume Enhancement** - AI-powered resume improvement suggestions
- **Cover Letter Generation** - Personalized cover letters based on job descriptions
- **Mock Interview Questions** - AI-generated interview questions
- **Career Path Predictions** - Future role recommendations
- **Design Feedback** - Resume formatting and readability analysis

### 📊 Analytics & Reporting
- **Interactive Dashboard** - Real-time analytics and progress tracking
- **Multi-format Reports** - Export as PDF, DOCX, or Excel
- **Historical Analysis** - Track improvement over time
- **Skill Tracking** - Monitor skill development progress

### 🎨 User Experience
- **Modern Glass-morphism UI** - Beautiful, responsive design
- **Real-time Notifications** - Instant feedback and status updates
- **File Upload Support** - PDF, DOCX, TXT file formats
- **Mobile Responsive** - Works on all devices

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key
- Gmail account (for email authentication)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/resumeinsight.git
   cd resumeinsight
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   # Copy example .env file
   cp .env.example .env
   
   # Edit .env with your settings
   nano .env
   ```
   
   **Required .env variables:**
   ```env
   # Gemini API
   GEMINI_API_KEY=your_gemini_api_key_here
   
   # SMTP Email (for authentication)
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   SMTP_USERNAME=your-email@gmail.com
   SMTP_PASSWORD=your-gmail-app-password
   SMTP_FROM_EMAIL=your-email@gmail.com
   
   # App Configuration
   SECRET_KEY=your-secret-key
   APP_BASE_URL=http://127.0.0.1:5000
   ```
   
   **Get Gmail App Password:**
   1. Enable 2FA: https://myaccount.google.com/security
   2. Generate App Password: https://myaccount.google.com/apppasswords
   3. Use the 16-character password in SMTP_PASSWORD

4. **Verify setup**
   ```bash
   python verify_setup.py
   ```

5. **Initialize database**
   ```bash
   python init_database.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Open in browser**
   ```
   http://127.0.0.1:5000
   ```

### 🐘 PostgreSQL Setup (Optional - Recommended for Production)

For better performance and scalability, migrate to PostgreSQL:

```bash
# 1. Get Neon DB connection string from https://neon.tech
# 2. Add to .env
DATABASE_URL=postgresql://user:pass@host/db?sslmode=require

# 3. Install PostgreSQL driver
pip install psycopg2-binary

# 4. Run migration (if you have existing SQLite data)
python migrate_to_postgres.py

# 5. Or initialize fresh database
python init_database.py
```

**📚 See [PostgreSQL Migration Guide](POSTGRES_MIGRATION_GUIDE.md) for detailed instructions**

**⚡ See [Quick Start Guide](QUICK_START_POSTGRES.md) for 5-minute setup**

### ☁️ Cloudinary Setup (Recommended for Production)

For persistent file storage on Vercel and other serverless platforms:

```bash
# 1. Sign up at https://cloudinary.com (Free!)
# 2. Get your credentials from dashboard
# 3. Add to .env
CLOUDINARY_CLOUD_NAME=your-cloud-name
CLOUDINARY_API_KEY=your-api-key
CLOUDINARY_API_SECRET=your-api-secret

# 4. Files will automatically be stored in Cloudinary
```

**Benefits:**
- ✅ Persistent storage (files won't disappear on Vercel)
- ✅ Fast CDN delivery globally
- ✅ 25 GB free storage
- ✅ Automatic file cleanup
- ✅ Zero infrastructure management

**📚 Setup Guides:**
- ⚡ [5-Minute Quick Start](CLOUDINARY_QUICK_START.md)
- 📖 [Complete Setup Guide](CLOUDINARY_SETUP.md)
- 🔄 [Database Migration](DATABASE_MIGRATION.md)

### 🧪 Test Authentication

```bash
# Run comprehensive authentication tests
python test_auth_flow.py
```

**Quick Guides:**
- 📖 [Complete Setup Guide](QUICKSTART.md)
- 🔐 [Authentication Guide](AUTHENTICATION_COMPLETE_GUIDE.md)
- ⚙️ [Configuration Details](.env.example)

## 🎯 How to Use

### 1. Register/Login
- Create a new account or login with existing credentials
- Access the beautiful dashboard with analytics

### 2. Upload Resume
- Upload your resume (PDF, DOCX, or TXT)
- System validates and extracts text automatically

### 3. Add Job Description
- Paste the job description directly in the text area
- No file upload needed - just copy and paste

### 4. Analyze & Enhance
- Get comprehensive AI analysis with scores
- View matched/missing skills
- Get actionable improvement suggestions
- Generate cover letters and interview questions

### 5. Export Reports
- Download detailed reports in multiple formats
- Track progress over time
- Share results with mentors or coaches

## 🏗️ Architecture

### Backend
- **Flask** - Web framework
- **SQLAlchemy** - Database ORM
- **Google Gemini** - AI analysis engine
- **Cloudinary** - Cloud file storage (optional)
- **ReportLab** - PDF generation
- **OpenPyXL** - Excel export

### Frontend
- **Tailwind CSS** - Utility-first CSS framework
- **Vanilla JavaScript** - Enhanced user interactions
- **Chart.js** - Analytics visualizations
- **Glass-morphism Design** - Modern UI aesthetics

### Database
- **SQLite** - Default for local development
- **PostgreSQL** - Production-ready with Neon DB support
- **User Management** - Secure authentication
- **Analysis History** - Track all analyses
- **Skill Tracking** - Monitor progress

## 📊 API Endpoints

### Authentication
- `POST /login` - User login
- `POST /register` - User registration
- `GET /logout` - User logout

### Analysis
- `POST /api/upload` - Upload resume files
- `POST /api/analyze` - Analyze resume vs job description
- `POST /api/enhance` - AI resume enhancement
- `POST /api/cover-letter` - Generate cover letter
- `POST /api/mock-interview` - Generate interview questions

### Reports & Analytics
- `GET /api/analytics` - User analytics
- `POST /api/generate-report` - Export reports
- `GET /api/admin/analytics` - Admin analytics

## 🔧 Configuration

### Environment Variables
```env
# AI API
GEMINI_API_KEY=your_gemini_api_key

# Security
SECRET_KEY=your_secret_key

# Database (choose one)
# PostgreSQL (production)
DATABASE_URL=postgresql://user:pass@host/db?sslmode=require
# SQLite (development - used if DATABASE_URL not set)
# DATABASE_URL=

# Upload limits
MAX_CONTENT_LENGTH=52428800  # 50MB
```

### Customization
- Modify `static/style.css` for UI customization
- Update `templates/` for layout changes
- Extend AI prompts in analysis functions
- Add new languages in language selector

## 🛡️ Security Features

- **Input Validation** - Comprehensive input sanitization
- **File Type Validation** - Secure file upload handling
- **SQL Injection Protection** - SQLAlchemy ORM protection
- **Authentication Required** - Secure API endpoints
- **Error Handling** - Graceful error management

## 🎨 UI/UX Features

- **Responsive Design** - Works on all screen sizes
- **Dark Theme** - Professional dark interface
- **Smooth Animations** - Delightful micro-interactions
- **Loading States** - Clear feedback during processing
- **Notification System** - Real-time status updates
- **Progress Indicators** - Visual feedback for long operations

## 📈 Performance

- **Optimized AI Calls** - Efficient prompt engineering
- **Lazy Loading** - Fast initial page loads
- **Caching Strategy** - Reduced redundant processing
- **Error Recovery** - Robust error handling
- **File Cleanup** - Automatic temporary file management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Google ResumeInsight** - For powerful AI analysis capabilities
- **Tailwind CSS** - For beautiful, responsive design
- **Flask Community** - For excellent web framework
- **Open Source Community** - For inspiration and tools

## 🆘 Support

- **Documentation**: Check the wiki for detailed guides
- **Issues**: Report bugs on GitHub Issues
- **Discussions**: Join GitHub Discussions for questions
- **Email**: support@resumeinsight.com

## 🔮 Roadmap

- [ ] **Multi-language Resume Support** - Support for non-English resumes
- [ ] **Industry-specific Analysis** - Tailored analysis for different industries
- [ ] **Video Resume Analysis** - AI analysis of video resumes
- [ ] **Skill Certification Integration** - Connect with certification platforms
- [ ] **Team Collaboration** - Share analyses with teams
- [ ] **Advanced Analytics** - More detailed insights and trends
- [ ] **Mobile App** - Native mobile applications
- [ ] **API for Developers** - Public API for integrations

---

<div align="center">
  <p><strong>Made with ❤️ by the ResumeInsight Team</strong></p>
  <p>Transform your career with AI-powered insights</p>
</div>