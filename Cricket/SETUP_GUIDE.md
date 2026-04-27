# 🚀 Batsman vs Bowler Head-to-Head Analyzer - Setup Guide

Complete step-by-step guide to install, configure, and run the Cricket Analytics Dashboard.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation Steps](#installation-steps)
3. [Configuration](#configuration)
4. [Running the Application](#running-the-application)
5. [Database Initialization](#database-initialization)
6. [Troubleshooting](#troubleshooting)
7. [First-Time User Guide](#first-time-user-guide)

---

## Prerequisites

### System Requirements

- **OS**: Windows, macOS, or Linux
- **Python**: 3.8 or higher
- **Memory**: Minimum 2GB RAM (4GB recommended)
- **Disk Space**: 500MB
- **Internet**: Required for initial data scraping

### Check Python Installation

Open terminal/command prompt and run:

```bash
python --version
```

Expected output: `Python 3.8.x` or higher

If Python is not installed:
- **Windows**: Download from [python.org](https://www.python.org/downloads/)
- **macOS**: Use Homebrew: `brew install python3`
- **Linux**: `sudo apt-get install python3`

### Check pip Installation

```bash
pip --version
```

Expected output: `pip x.x.x`

---

## Installation Steps

### Step 1: Create Project Directory

Navigate to your desired location and create the project folder:

**Windows:**
```bash
cd Desktop
mkdir Cricket
cd Cricket
```

**macOS/Linux:**
```bash
mkdir ~/Cricket
cd ~/Cricket
```

### Step 2: Create Virtual Environment (Recommended)

Virtual environments isolate project dependencies from system Python.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

✓ Prompt should change to show `(venv)` prefix

### Step 3: Download Project Files

Copy all project files to the Cricket directory:
- `app.py`
- `database.py`
- `scraper.py`
- `analysis.py`
- `utils.py`
- `config.py`
- `requirements.txt`
- `init_database.py`
- `README.md`

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

⏳ This will take 2-5 minutes depending on your internet speed.

**Expected output:**
```
Successfully installed streamlit==1.28.0 plotly==5.17.0 ...
```

Verify installation:
```bash
python -c "import streamlit; print(streamlit.__version__)"
```

---

## Configuration

### Option 1: Default Configuration (Recommended for First-Time Users)

The application works with default settings. No configuration needed!

### Option 2: Custom Configuration

Edit `config.py` to customize:

**Change Sample Players:**
```python
SAMPLE_BATSMEN = [
    "Your Batsman Name",
    "Another Player",
]

SAMPLE_BOWLERS = [
    "Your Bowler Name",
    "Another Bowler",
]
```

**Change Cache Duration:**
```python
CACHE_FRESHNESS_DAYS = 7  # Change to desired number
```

**Change Color Scheme:**
```python
PRIMARY_COLOR = "#667eea"    # Change hex color
SECONDARY_COLOR = "#764ba2"  # Change hex color
```

**Enable Debug Mode:**
```python
DEBUG_MODE = True  # Enable detailed logging
```

---

## Running the Application

### Method 1: Quick Start (Windows)

Create a file `run.bat`:
```batch
@echo off
call venv\Scripts\activate
streamlit run app.py
pause
```

Double-click `run.bat` to start the application.

### Method 2: Command Line (All Platforms)

**Step 1: Activate virtual environment (if using one)**

Windows:
```bash
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

**Step 2: Run Streamlit app**

```bash
streamlit run app.py
```

**Expected output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

**Step 3: Application opens automatically**
- If not, manually open: http://localhost:8501 in your browser
- Press `CTRL+C` in terminal to stop the application

### Method 3: Using Python Directly

```bash
python -m streamlit run app.py
```

---

## Database Initialization

### Automatic Initialization

The database is automatically created on first run. Sample data is generated if the database is empty.

### Manual Initialization with Sample Data

Run the initialization script:

```bash
python init_database.py
```

**Expected output:**
```
============================================================
🌱 CRICKET ANALYZER - DATABASE SEEDING
============================================================
📊 Generating 5-7 batsman-bowler combinations...
  ✓ Virat Kohli vs Jasprit Bumrah: 12 matches inserted
  ✓ Rohit Sharma vs Pat Cummins: 10 matches inserted
  ...
✓ Total matches inserted: 85
...
✅ Database seeding completed successfully!
```

### Clear and Reseed Database

If you want to reset with fresh data:

```bash
python init_database.py --reset
```

### Clear Database Only

```bash
python init_database.py --clear
```

---

## Troubleshooting

### Issue 1: Python Not Found

**Error:**
```
'python' is not recognized as an internal or external command
```

**Solution:**
- Add Python to PATH during installation
- Use `python3` instead of `python`
- Use full path: `C:\Python311\python.exe app.py`

### Issue 2: Module Not Found

**Error:**
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solution:**
```bash
# Ensure virtual environment is activated (should see (venv) in prompt)
pip install -r requirements.txt
```

### Issue 3: Permission Denied

**Error:**
```
PermissionError: [Errno 13] Permission denied
```

**Solution:**
- Run command prompt as Administrator (Windows)
- Use `sudo` on macOS/Linux: `sudo pip install ...`

### Issue 4: Port Already in Use

**Error:**
```
Error: Port 8501 is already in use
```

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port=8502
```

Or kill the process using port 8501:

**Windows:**
```bash
netstat -ano | findstr :8501
taskkill /PID <PID> /F
```

**macOS/Linux:**
```bash
lsof -i :8501
kill -9 <PID>
```

### Issue 5: Database Locked Error

**Error:**
```
sqlite3.OperationalError: database is locked
```

**Solution:**
1. Close all instances of the application
2. Delete `players.db` file (will recreate automatically)
3. Restart application

### Issue 6: Virtual Environment Issues

**If virtual environment won't activate:**

**Windows:**
```bash
# Try alternative activation
call venv\Scripts\activate.bat
```

**Recreate virtual environment:**
```bash
rmdir venv /s /q  # Windows
rm -rf venv       # macOS/Linux

python -m venv venv
```

### Issue 7: Streamlit Not Starting

**Error:**
```
StreamlitAPIException: ...
```

**Solution:**
1. Update Streamlit: `pip install --upgrade streamlit`
2. Clear Streamlit cache: Delete `.streamlit` folder in home directory
3. Restart terminal and try again

---

## First-Time User Guide

### Step 1: Start Application

```bash
streamlit run app.py
```

### Step 2: Explore Dashboard

1. **Sidebar Settings:**
   - Select any batsman from dropdown
   - Select any bowler from dropdown
   - Choose match format (All/T20/ODI/Test)

2. **View Statistics:**
   - Top metrics cards show summary
   - Multiple tabs for detailed analysis

3. **Interact with Charts:**
   - Hover over charts for values
   - Click legend items to show/hide data
   - Use zoom/pan tools on charts

### Step 3: Try Different Combinations

- Select different player combinations
- Change match formats
- Compare performance across formats

### Step 4: Understand Metrics

**Strike Rate**: Runs per 100 balls (higher = more aggressive)

**Average**: Runs per dismissal (higher = more consistent)

**Boundary %**: Runs from 4s & 6s (higher = boundary reliant)

**Not Out %**: Matches not dismissed (higher = more stable)

### Step 5: Export Data

- Download detailed report as text file
- View raw match data in expandable section

### Step 6: Refresh Data

- Use "Force Refresh" checkbox for new data
- Use "Clear Cache" button to reset cache

---

## File Structure After Setup

```
Cricket/
├── app.py                  # Main dashboard
├── database.py             # Database operations
├── scraper.py              # Data scraping
├── analysis.py             # Analytics engine
├── utils.py                # Utility functions
├── config.py               # Configuration
├── init_database.py        # Database initialization
├── requirements.txt        # Dependencies
├── README.md              # Project documentation
├── SETUP_GUIDE.md         # This file
├── players.db             # SQLite database (auto-created)
├── .streamlit/            # Streamlit config (auto-created)
├── .gitignore            # Git configuration
└── venv/                 # Virtual environment (auto-created)
```

---

## Next Steps

1. **Explore Sample Data**: Select different players and examine their statistics
2. **Customize Players**: Edit `config.py` to add your favorite players
3. **Read Documentation**: Review `README.md` for detailed feature explanations
4. **Try Advanced Features**: Experiment with different filters and formats
5. **Extend Functionality**: Integrate real cricket APIs or data sources

---

## Performance Tips

### Make Application Faster

1. **Reduce Data Volume:**
   - Clear old cache: `python init_database.py --clear`
   - Regenerate: `python init_database.py`

2. **Close Unused Tabs:**
   - Close unused browser tabs/applications
   - Allocate more RAM if available

3. **Browser Performance:**
   - Use Chrome/Edge for best performance
   - Clear browser cache regularly

### Database Optimization

- Database is auto-optimized for queries
- Indices created on frequently used columns
- Cache automatically cleared monthly

---

## Getting Help

### Debug Mode

Enable verbose logging:

Edit `config.py`:
```python
DEBUG_MODE = True
VERBOSE_LOGGING = True
```

Rerun application for detailed logs.

### Common Questions

**Q: How do I add real cricket data?**
A: Modify `scraper.py` to integrate ESPN Cricinfo or Cricsheet APIs.

**Q: Can I use this with real database?**
A: Yes, modify `database.py` to use PostgreSQL/MySQL instead of SQLite.

**Q: How do I deploy this online?**
A: Use Streamlit Cloud (free) or deploy on Heroku/AWS.

**Q: Can I add more players?**
A: Yes, edit `config.py` SAMPLE_BATSMEN and SAMPLE_BOWLERS lists.

---

## System Requirements Summary

| Component | Requirement |
|-----------|-------------|
| Python | 3.8+ |
| RAM | 2GB minimum |
| Disk Space | 500MB |
| Internet | For initial scraping |
| Browser | Chrome, Firefox, Safari, Edge |
| Terminal | Bash, PowerShell, Command Prompt |

---

## Quick Reference Commands

```bash
# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database with sample data
python init_database.py

# Run application
streamlit run app.py

# Use different port
streamlit run app.py --server.port=8502

# Run with custom config
streamlit run app.py --config.theme.primaryColor=blue

# Deactivate virtual environment
deactivate
```

---

## Support & Resources

- **Streamlit Docs**: https://docs.streamlit.io
- **Plotly Docs**: https://plotly.com/python/
- **Pandas Docs**: https://pandas.pydata.org
- **SQLite Docs**: https://www.sqlite.org/docs.html

---

**Version**: 1.0  
**Last Updated**: April 2026
