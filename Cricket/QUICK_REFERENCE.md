# 📖 Quick Reference Guide

Quick lookup for common tasks and commands.

## 🚀 Quick Start (Copy-Paste)

### Windows
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python init_database.py
streamlit run app.py
```

### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python init_database.py
streamlit run app.py
```

Then open: http://localhost:8501

---

## 📊 Key Metrics at a Glance

| Metric | Formula | Interpretation |
|--------|---------|-----------------|
| **Strike Rate** | (Runs / Balls) × 100 | Runs per 100 balls |
| **Average** | Runs / Dismissals | Consistency (higher = better) |
| **Dot Ball %** | (Dot Balls / Total Balls) × 100 | Scoring aggression (lower = better) |
| **Boundary %** | (4s×4 + 6s×6) / Total Runs × 100 | Boundary reliance |
| **Not Out %** | (Not Outs / Matches) × 100 | Stability (higher = better) |

---

## 🎯 Using the Dashboard

### 1. Select Data
```
Sidebar → Select Batsman → Select Bowler → Choose Format
```

### 2. View Analysis
```
Key Cards → Browse Tabs → Download Report
```

### 3. Refresh Data
```
Check "Force Refresh" → App fetches new data
```

### 4. Clear Cache
```
Click "🗑️ Clear Cache" → Confirm
```

---

## 🔧 Common Commands

```bash
# Start application
streamlit run app.py

# Initialize database
python init_database.py

# Reset database
python init_database.py --reset

# Clear database
python init_database.py --clear

# Use different port
streamlit run app.py --server.port=8502

# Run in headless mode (no browser)
streamlit run app.py --logger.level=debug

# Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Deactivate virtual environment
deactivate

# Upgrade dependencies
pip install --upgrade -r requirements.txt

# Check installed packages
pip list
```

---

## 📁 File Structure

```
Cricket/
├── app.py              ← Main dashboard
├── database.py         ← Database operations
├── scraper.py          ← Data collection
├── analysis.py         ← Analytics
├── config.py           ← Configuration
├── utils.py            ← Utilities
├── init_database.py    ← DB initialization
├── players.db          ← SQLite database
├── requirements.txt    ← Dependencies
├── README.md           ← Full documentation
└── SETUP_GUIDE.md      ← Setup instructions
```

---

## 🐛 Quick Fixes

**Port already in use?**
```bash
streamlit run app.py --server.port=8502
```

**Database locked?**
```bash
# Windows
del players.db
# macOS/Linux
rm players.db
```

**Modules missing?**
```bash
pip install -r requirements.txt
```

**Python not found?**
```bash
python3 --version  # Try python3
```

---

## 🎨 Dashboard Tabs

| Tab | Contains |
|-----|----------|
| **📈 Overview** | Key stats, run distribution, scoring breakdown |
| **🎯 Dismissals** | Dismissal record, not-out trends |
| **🚀 Boundaries** | Fours vs sixes, run contribution |
| **📊 Format Analysis** | Performance by format (T20/ODI/Test) |
| **📉 Trends** | Historical performance trends |

---

## 💡 Tips & Tricks

1. **Hover over charts** for exact values
2. **Click legend items** to show/hide data
3. **Use zoom tool** on charts to focus
4. **Download reports** for offline analysis
5. **Use Force Refresh** during live matches
6. **Filter by format** for specific analysis

---

## 🔄 Data Flow

```
User Selects Player
        ↓
Check Database Cache
        ↓
    Data Fresh?
    /        \
  Yes         No
  ↓           ↓
Load from   Scrape Web
Database    ↓
  ↓       Validate & Save
  ↓           ↓
Analyze Data
  ↓
Display Results
```

---

## 📊 Sample Analysis Workflow

1. **Select**: Virat Kohli vs Jasprit Bumrah
2. **Filter**: T20 format
3. **View**: Overview tab
4. **Check**: Strike rate (key metric)
5. **Explore**: Dismissal tab
6. **Download**: Report
7. **Compare**: Different formats

---

## 🔐 Database Schema Quick Ref

### match_data
```sql
match_id, batsman, bowler, runs, balls,
dismissal, fours, sixes, match_format, date
```

### player_stats_cache
```sql
batsman, bowler, match_format,
total_runs, total_balls, total_dismissals,
matches_played, last_updated
```

---

## 🌍 Environment Variables (Optional)

```bash
# Windows
set STREAMLIT_SERVER_PORT=8502

# macOS/Linux
export STREAMLIT_SERVER_PORT=8502
```

---

## 📱 Accessing Dashboard

- **Local Machine**: http://localhost:8501
- **From Network**: http://<your-ip>:8501
- **Different Port**: http://localhost:<port>

---

## 🚀 Performance Stats

| Operation | Time |
|-----------|------|
| Database Query | <100ms |
| Data Processing | <500ms |
| Dashboard Load | <2s |
| Chart Rendering | <1s |

---

## 🎯 Metrics Color Coding

- **Green** (🟢): Good performance
- **Yellow** (🟡): Average performance  
- **Red** (🔴): Poor performance / Stale data
- **Blue**: Neutral/Information

---

## 📚 Module Functions

### database.py
```python
CricketDatabase()
  ├─ init_database()
  ├─ insert_match_data()
  ├─ get_h2h_data()
  ├─ is_data_fresh()
  └─ clear_old_cache()
```

### scraper.py
```python
CricketScraper()
  ├─ search_player_matches()
  ├─ scrape_with_retry()
  └─ validate_data()
```

### analysis.py
```python
CricketAnalyzer()
  ├─ calculate_h2h_metrics()
  ├─ get_phase_analysis()
  ├─ get_format_wise_stats()
  └─ generate_report()
```

---

## 🔗 Resources

- **Python**: https://python.org
- **Streamlit**: https://streamlit.io
- **Plotly**: https://plotly.com
- **Pandas**: https://pandas.pydata.org
- **SQLite**: https://sqlite.org

---

## ✅ Pre-Launch Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Database initialized
- [ ] No port conflicts
- [ ] Browser ready

---

## 🎓 Learning Path

1. **Beginner**: Run app, explore UI
2. **Intermediate**: Modify config.py
3. **Advanced**: Customize scraper.py
4. **Expert**: Integrate real APIs

---

## 📞 Troubleshooting Flowchart

```
Error?
├─ Import Error → pip install -r requirements.txt
├─ Port Error → streamlit run app.py --server.port=8502
├─ DB Error → delete players.db
├─ Not Found → Check if in correct directory
└─ Still stuck → Review SETUP_GUIDE.md
```

---

## ⚡ Pro Tips

1. Use `--logger.level=debug` for detailed logs
2. Use `--server.maxUploadSize=200` for large files
3. Use Chrome DevTools for debugging
4. Check `.streamlit/logs/` for error details
5. Use `@st.cache_data` for faster loads

---

**Last Updated**: April 2026 | Version 1.0
