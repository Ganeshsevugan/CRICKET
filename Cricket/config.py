"""
Configuration Module - Settings and Constants
Centralized configuration for the cricket analytics application
"""

import os
from pathlib import Path

# ═══════════════════════════════════════════════════════════════════════════════
# APPLICATION SETTINGS
# ═══════════════════════════════════════════════════════════════════════════════

# App name and version
APP_NAME = "Cricket H2H Analyzer"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Batsman vs Bowler Head-to-Head Analysis Dashboard"

# ═══════════════════════════════════════════════════════════════════════════════
# DATABASE SETTINGS
# ═══════════════════════════════════════════════════════════════════════════════

# Database path
DB_PATH = os.path.join(os.path.dirname(__file__), "players.db")

# Cache settings (in days)
CACHE_FRESHNESS_DAYS = 7
AUTO_CLEAR_CACHE_DAYS = 30

# ═══════════════════════════════════════════════════════════════════════════════
# SCRAPER SETTINGS
# ═══════════════════════════════════════════════════════════════════════════════

# Scraper retry settings
MAX_RETRIES = 3
RETRY_WAIT_SECONDS = 2

# Request timeout (seconds)
REQUEST_TIMEOUT = 10

# User agent for requests
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

# ═══════════════════════════════════════════════════════════════════════════════
# CRICKET DATA SETTINGS
# ═══════════════════════════════════════════════════════════════════════════════

# Match formats
MATCH_FORMATS = ["All", "T20", "ODI", "Test"]

# Phases (overs)
PHASE_RANGES = {
    "Powerplay": (0, 6),    # Overs 0-6
    "Middle": (7, 15),      # Overs 7-15
    "Death": (16, 20),      # Overs 16-20
}

# ═══════════════════════════════════════════════════════════════════════════════
# STREAMLIT SETTINGS
# ═══════════════════════════════════════════════════════════════════════════════

# Page layout
PAGE_LAYOUT = "wide"
INITIAL_SIDEBAR_STATE = "expanded"

# Color scheme
PRIMARY_COLOR = "#667eea"
SECONDARY_COLOR = "#764ba2"
BACKGROUND_COLOR = "#f0f2f6"

# Caching
STREAMLIT_CACHE_TTL_SECONDS = 3600  # 1 hour

# ═══════════════════════════════════════════════════════════════════════════════
# SAMPLE DATA
# ═══════════════════════════════════════════════════════════════════════════════

# Sample batsmen
SAMPLE_BATSMEN = [
    "Virat Kohli",
    "Rohit Sharma",
    "Babar Azam",
    "Joe Root",
    "Steve Smith",
    "Kane Williamson",
    "AB de Villiers",
    "MS Dhoni",
    "Suresh Raina",
    "Shikhar Dhawan",
]

# Sample bowlers
SAMPLE_BOWLERS = [
    "Jasprit Bumrah",
    "Pat Cummins",
    "Kagiso Rabada",
    "Trent Boult",
    "Yuzvendra Chahal",
    "Ravichandran Ashwin",
    "Rashid Khan",
    "Lasith Malinga",
    "Mitchell Starc",
    "Bhuvneshwar Kumar",
]

# ═══════════════════════════════════════════════════════════════════════════════
# LOGGING SETTINGS
# ═══════════════════════════════════════════════════════════════════════════════

LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# ═══════════════════════════════════════════════════════════════════════════════
# DATA VALIDATION
# ═══════════════════════════════════════════════════════════════════════════════

# Min/max validation ranges
MIN_RUNS = 0
MAX_RUNS = 1000
MIN_BALLS = 0
MAX_BALLS = 500

# Required fields for match data
REQUIRED_FIELDS = [
    'match_id',
    'batsman',
    'bowler',
    'runs',
    'balls',
    'dismissal',
    'match_format',
    'date'
]

# ═══════════════════════════════════════════════════════════════════════════════
# API ENDPOINTS (For future integration)
# ═══════════════════════════════════════════════════════════════════════════════

# Cricinfo endpoints
CRICINFO_BASE_URL = "https://www.espncricinfo.com"
CRICINFO_API_URL = "https://api.cricinfo.com"

# Cricsheet endpoints
CRICSHEET_BASE_URL = "https://cricsheet.org"
CRICSHEET_DOWNLOADS_URL = "https://cricsheet.org/downloads/"

# ═══════════════════════════════════════════════════════════════════════════════
# FEATURE FLAGS
# ═══════════════════════════════════════════════════════════════════════════════

# Enable/disable features
ENABLE_REAL_TIME_DATA = False  # Set to True when API integration is ready
ENABLE_PREDICTIONS = False     # Set to True when ML model is ready
ENABLE_USER_ACCOUNTS = False   # Set to True for multi-user support

# ═══════════════════════════════════════════════════════════════════════════════
# PERFORMANCE SETTINGS
# ═══════════════════════════════════════════════════════════════════════════════

# Data sampling for visualization (number of records)
MAX_RECORDS_FOR_CHART = 500
MAX_RECORDS_FOR_TABLE = 1000

# Database query timeout (seconds)
DB_QUERY_TIMEOUT = 30

# ═══════════════════════════════════════════════════════════════════════════════
# HELPER FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def get_project_root() -> Path:
    """Get project root directory"""
    return Path(__file__).parent

def get_database_path() -> str:
    """Get full database path"""
    return os.path.join(get_project_root(), "players.db")

def get_required_packages() -> list:
    """Get list of required packages"""
    return [
        "streamlit>=1.28.0",
        "plotly>=5.17.0",
        "pandas>=2.0.3",
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.2",
        "selenium>=4.13.0",
        "numpy>=1.24.3",
    ]

# ═══════════════════════════════════════════════════════════════════════════════
# DEBUG SETTINGS
# ═══════════════════════════════════════════════════════════════════════════════

DEBUG_MODE = False
VERBOSE_LOGGING = False
GENERATE_SAMPLE_DATA = True  # Generate sample data if DB is empty
