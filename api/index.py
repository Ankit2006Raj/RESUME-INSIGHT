from flask import Flask, render_template, request, jsonify, send_file, session, redirect, url_for
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
import os
import json
import re
import sqlite3
from datetime import datetime, timedelta
import io
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
import google.generativeai as genai
import PyPDF2
import docx
from pathlib import Path
from functools import wraps
import threading
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
import base64
from collections import Counter
import statistics
from dotenv import load_dotenv

load_dotenv()

# Import the main app from parent directory
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app

# Vercel requires the app to be named 'app'
application = app

# This is needed by Vercel's Python runtime
if __name__ == "__main__":
    app.run()
