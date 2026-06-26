# 🚀 ResumeInsight - AI-Powered Resume Analysis Platform

<div align="center">
  <img src="static/logo.png" alt="ResumeInsight Logo" width="200"/>
  
  <br/>
  <strong>The most advanced AI-powered resume analysis and enhancement platform</strong>
  <br/><br/>
  
  [![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
  [![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com)
  [![ResumeInsight](https://img.shields.io/badge/Gemini-2.5%20Flash-purple.svg)](https://ai.google.dev)
  [![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
</div>

---

## 👨‍💻 Author

**Ankit Raj**
- 💼 **LinkedIn**: [linkedin.com/in/ankit2006raj](https://www.linkedin.com/in/ankit2006raj)
- 🐙 **GitHub**: [github.com/Ankit2006Raj](https://github.com/Ankit2006Raj)
- ✉️ **Email**: [ankit9905163014@gmail.com](mailto:ankit9905163014@gmail.com)

---

## ✨ Features

### 🎯 Core Analysis Features
- **AI-Powered Resume Analysis** - Comprehensive, deeply detailed analysis using Google Gemini 2.5 Flash.
- **Job Description Matching** - Smart matching against job requirements to identify exact keyword overlaps.
- **ATS Score Calculation** - Applicant Tracking System compatibility and formatting scoring.
- **Skill Gap Analysis** - Identifies missing skills, matched skills, and highlights core strengths.
- **Multi-language Support** - Perform analysis in English, Hindi, French, Spanish, and more.

### 🛠️ AI Tools Suite
- **Resume Enhancement** - Line-by-line AI-powered resume improvement suggestions.
- **Cover Letter Generation** - Personalized, high-converting cover letters based on specific job descriptions.
- **Mock Interview Questions** - Customized AI-generated interview prep questions tailored to the resume gaps.
- **Career Path Predictions** - Salary insights, industry trends, and future role recommendations.

### 📊 Analytics & Reporting
- **Interactive Dashboard** - Real-time analytics, dynamic progress tracking, and beautiful data visualizations using Chart.js.
- **Multi-format Reports** - Export detailed results as PDF, DOCX, or Excel.
- **Historical Analysis** - Track ATS score improvements over time.
- **Guest Analysis Flow** - Frictionless "Free Trial" mode allowing users to try the platform without logging in.

### 🎨 User Experience
- **Modern UI** - A premium, dynamic interface with stunning blue gradients, subtle glows, and glassmorphism.
- **Real-time Animations** - Skeleton loaders, smooth transitions, and non-blocking background processing.
- **File Upload Support** - Highly optimized parsing for PDF, DOCX, and TXT file formats.
- **100% Mobile Responsive** - Flawless experience across desktop, tablet, and mobile.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key (`GEMINI_API_KEY`)
- Gmail account (for email authentication & OTP verification)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Ankit2006Raj/RESUME-INSIGHT.git
   cd RESUME-INSIGHT
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   Create a `.env` file in the root directory:
   ```env
   # Gemini API
   GEMINI_API_KEY=your_gemini_api_key_here
   
   # SMTP Email (for authentication & OTP)
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   SMTP_USERNAME=your-email@gmail.com
   SMTP_PASSWORD=your-gmail-app-password
   SMTP_FROM_EMAIL=your-email@gmail.com
   
   # App Configuration
   SECRET_KEY=your-secret-key-for-flask
   APP_BASE_URL=http://127.0.0.1:5000
   ```
   *Note: For Gmail, use an App Password, not your regular account password.*

4. **Initialize database**
   ```bash
   python init_database.py
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   ```
   http://127.0.0.1:5002
   ```

---

## 🏗️ Architecture & Tech Stack

### Backend
- **Flask** - Core Web Framework
- **SQLAlchemy** - Database ORM with Connection Pooling
- **Google Gemini SDK** - Core AI analysis engine
- **Cloudinary** - Persistent Cloud file storage
- **PyPDF2 / Python-Docx** - High-performance document parsing

### Frontend
- **Tailwind CSS** - Utility-first styling with premium UI tokens
- **Vanilla JavaScript** - Optimized, non-blocking asynchronous fetch requests
- **Chart.js** - Interactive Analytics visualizations

### Database
- **SQLite** - Default for local development
- **PostgreSQL** - Production-ready deployment support (Neon DB)

---

## ⚡ Performance Optimizations

ResumeInsight is built for maximum speed and scale:
- **Aggressive AI Caching**: Uses `lru_cache` and input hashing to instantly return results for repeated queries.
- **Database Indexing**: Optimized foreign key lookups to transform O(N) queries into O(1).
- **Asynchronous Processing**: Background thread pooling for slow network requests and complex PDF extractions.
- **Frontend Optimization**: Script deferment and image lazy-loading to achieve near-perfect Lighthouse scores.

---

## 🤝 Contributing

Contributions are always welcome!
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">
  <p><strong>Made with ❤️ by Ankit Raj</strong></p>
  <p>Transform your career with AI-powered insights</p>
</div>