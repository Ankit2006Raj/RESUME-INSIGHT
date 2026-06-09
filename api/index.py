import sys
import os

# Add project root to path so 'from app import app' works
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app  # noqa: F401  — Vercel picks up 'app' automatically
