# 🏗️ Architecture & Design Document

Comprehensive technical architecture and design decisions for the Cricket H2H Analyzer.

## Table of Contents

1. [System Architecture](#system-architecture)
2. [Design Patterns](#design-patterns)
3. [Data Flow](#data-flow)
4. [Module Responsibilities](#module-responsibilities)
5. [API Contracts](#api-contracts)
6. [Error Handling](#error-handling)
7. [Performance Considerations](#performance-considerations)
8. [Security Measures](#security-measures)
9. [Scalability](#scalability)
10. [Testing Strategy](#testing-strategy)

---

## System Architecture

### High-Level Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                    User Interface Layer                       │
│  ┌──────────────────────────────────────────────────────────┐│
│  │  Streamlit Dashboard (app.py)                            ││
│  │  - Player Selection                                      ││
│  │  - Format Filtering                                      ││
│  │  - Visualization                                         ││
│  │  - Report Generation                                     ││
│  └──────────────────────────────────────────────────────────┘│
└────────────────┬─────────────────────────────────────────────┘
                 │
┌────────────────▼─────────────────────────────────────────────┐
│              Application/Business Logic Layer                 │
│  ┌──────────────────────────────────────────────────────────┐│
│  │ Analysis Engine (analysis.py)                            ││
│  │ - Metric Calculation                                     ││
│  │ - Statistical Processing                                 ││
│  │ - Phase Analysis                                         ││
│  │ - Format Filtering                                       ││
│  └──────────────────────────────────────────────────────────┘│
│                                                               │
│  ┌──────────────────────────────────────────────────────────┐│
│  │ Configuration & Utilities (config.py, utils.py)          ││
│  │ - Settings Management                                    ││
│  │ - Helper Functions                                       ││
│  │ - Data Validation                                        ││
│  └──────────────────────────────────────────────────────────┘│
└────────────────┬────────────────┬──────────────┬─────────────┘
                 │                │              │
┌────────────────▼──┐  ┌──────────▼──┐  ┌───────▼──────────┐
│  Scraper Layer    │  │ Cache Layer │  │  Utils Layer    │
│  (scraper.py)     │  │ (database.py) │ │  (utils.py)     │
│                   │  │               │ │                 │
│ - Web Scraping    │  │ - SQLite      │ │ - Validation    │
│ - Data Collection │  │ - Caching     │ │ - Formatting    │
│ - Validation      │  │ - Query Ops   │ │ - Calculations  │
│ - Retry Logic     │  │               │ │                 │
└────────────────┬──┘  └──────────┬──┘  └───────┬──────────┘
                 │                │              │
└────────────────┴────────────────┴──────────────┘
                 │
┌────────────────▼─────────────────────────────────────────────┐
│                    Data Layer                                 │
│  ┌──────────────────────────────────────────────────────────┐│
│  │  SQLite Database (players.db)                            ││
│  │  - match_data (Match-level information)                  ││
│  │  - player_stats_cache (Aggregated statistics)            ││
│  └──────────────────────────────────────────────────────────┘│
└──────────────────────────────────────────────────────────────┘
                 │
┌────────────────▼─────────────────────────────────────────────┐
│              External Data Sources                            │
│  - ESPN Cricinfo                                              │
│  - Cricsheet                                                  │
│  - Other Cricket APIs                                        │
└──────────────────────────────────────────────────────────────┘
```

### Layer Responsibilities

| Layer | Components | Responsibility |
|-------|-----------|-----------------|
| **Presentation** | app.py | User interface, visualization |
| **Business Logic** | analysis.py, config.py | Data processing, rules |
| **Data Access** | database.py, scraper.py | Data persistence & retrieval |
| **Utilities** | utils.py | Common functions, helpers |
| **Data Store** | SQLite | Persistent storage |

---

## Design Patterns

### 1. **Singleton Pattern (Database)**

```python
# Single database instance throughout application
db = CricketDatabase("players.db")
```

**Benefits:**
- Prevents multiple connections
- Ensures data consistency
- Efficient resource usage

### 2. **Factory Pattern (Analyzer)**

```python
# Create analyzer instances as needed
analyzer = CricketAnalyzer(data)
metrics = analyzer.calculate_h2h_metrics()
```

**Benefits:**
- Flexible object creation
- Encapsulates instantiation logic

### 3. **Strategy Pattern (Analysis)**

```python
# Different analysis strategies
metrics = analyzer.calculate_h2h_metrics()
trends = analyzer.get_performance_trend()
format_stats = analyzer.get_format_wise_stats()
```

**Benefits:**
- Multiple algorithms at runtime
- Easy to add new strategies

### 4. **Caching Pattern**

```python
@st.cache_data(ttl=3600)
def load_h2h_data(batsman, bowler, fmt):
    # Cached for 1 hour
    pass
```

**Benefits:**
- Performance optimization
- Reduced database queries
- Faster UI response

### 5. **Validation Pattern**

```python
def validate_match_data(data):
    # Comprehensive validation
    return is_valid, errors
```

**Benefits:**
- Data quality assurance
- Early error detection
- Consistent data

---

## Data Flow

### 1. User Interaction Flow

```
User Input
    ↓
Player Selection (Sidebar)
    ↓
Format Filter
    ↓
Data Request
    ↓
Check Cache
    ├─ Fresh Cache? → Load from DB
    └─ Stale/Missing? → Scrape Web
    ↓
Process Data
    ├─ Validate
    ├─ Clean
    └─ Aggregate
    ↓
Analysis
    ├─ Calculate Metrics
    ├─ Generate Stats
    └─ Create Trends
    ↓
Visualization
    ├─ Key Cards
    ├─ Charts
    └─ Tables
    ↓
Display Results
```

### 2. Data Persistence Flow

```
Scraped Data
    ↓
Validation
    ├─ Required Fields? 
    ├─ Valid Values?
    └─ Correct Types?
    ↓
Database Storage
    ├─ Insert match_data
    └─ Update player_stats_cache
    ↓
Query & Retrieve
    ├─ Filter by player
    ├─ Filter by format
    └─ Sort by date
    ↓
Cache Management
    ├─ Check freshness (7 days)
    └─ Auto-clear old data (30 days)
```

### 3. Scraping Flow

```
User Selects Players
    ↓
Check Database Cache
    ├─ Data exists? → Check freshness
    │   ├─ Fresh? → Return cached
    │   └─ Stale? → Proceed to scrape
    └─ No data? → Proceed to scrape
    ↓
Initiate Scraper
    ↓
Retry Logic (up to 3 times)
    ├─ Attempt 1
    ├─ Attempt 2 (after 2s wait)
    └─ Attempt 3 (after 4s wait)
    ↓
Extract Data
    ├─ From ESPN Cricinfo
    ├─ From Cricsheet
    └─ Generate Sample Data
    ↓
Validate Data
    └─ Check all fields
    ↓
Save to Database
    ├─ Insert records
    └─ Update cache
    ↓
Return to User
```

---

## Module Responsibilities

### app.py (650+ lines)
**Responsibility**: UI and User Interaction

**Key Responsibilities:**
- Page layout and styling
- Sidebar configuration
- Player selection
- Data caching and retrieval
- Visualization rendering
- Report generation

**Key Functions:**
```python
def load_h2h_data(batsman, bowler, fmt, refresh=False)
def display_statistics()
def create_visualizations()
```

**Dependencies:**
- streamlit
- plotly
- database.py
- analysis.py

### database.py (380+ lines)
**Responsibility**: Data Persistence and Caching

**Key Responsibilities:**
- SQLite database initialization
- CRUD operations
- Cache management
- Data freshness checking
- Query optimization

**Key Classes:**
```python
class CricketDatabase:
    - init_database()
    - insert_match_data()
    - get_h2h_data()
    - is_data_fresh()
    - clear_old_cache()
```

**Dependencies:**
- sqlite3
- pandas
- datetime

### scraper.py (300+ lines)
**Responsibility**: Data Collection

**Key Responsibilities:**
- Web scraping
- Data validation
- Retry logic
- Error handling
- Sample data generation

**Key Classes:**
```python
class CricketScraper:
    - search_player_matches()
    - _scrape_cricinfo()
    - _scrape_cricsheet_data()
    - validate_data()
```

**Dependencies:**
- requests
- beautifulsoup4
- datetime
- logging

### analysis.py (420+ lines)
**Responsibility**: Statistical Analysis

**Key Responsibilities:**
- Metric calculation
- Statistical processing
- Performance analysis
- Report generation

**Key Classes:**
```python
class CricketAnalyzer:
    - calculate_h2h_metrics()
    - get_phase_analysis()
    - get_format_wise_stats()
    - get_performance_trend()
    - generate_report()
```

**Dependencies:**
- pandas
- numpy
- logging

### config.py (250+ lines)
**Responsibility**: Configuration Management

**Key Responsibilities:**
- Centralized settings
- Feature flags
- Default values
- Constants

**Key Exports:**
```python
APP_NAME, APP_VERSION
DB_PATH, CACHE_FRESHNESS_DAYS
SAMPLE_BATSMEN, SAMPLE_BOWLERS
MATCH_FORMATS
```

### utils.py (400+ lines)
**Responsibility**: Utility Functions

**Key Responsibilities:**
- Data validation
- String manipulation
- Statistical calculations
- Cricket-specific utilities
- Export functionality

**Key Classes:**
```python
class DateUtils
class StringUtils
class ValidationUtils
class StatisticsUtils
class CricketUtils
class ExportUtils
```

### init_database.py (250+ lines)
**Responsibility**: Database Initialization

**Key Responsibilities:**
- Database seeding
- Sample data generation
- Database reset

**Key Functions:**
```python
def seed_database()
def generate_sample_matches()
def clear_database()
```

---

## API Contracts

### Database Module

#### CricketDatabase Class

```python
class CricketDatabase:
    
    def __init__(db_path: str = "players.db")
    # Initialize database, create tables
    
    def insert_match_data(match_data: List[Dict]) -> bool
    # Insert match records
    # Returns: Success status
    
    def get_h2h_data(batsman: str, bowler: str, 
                     match_format: Optional[str]) -> Optional[pd.DataFrame]
    # Retrieve H2H data
    # Returns: DataFrame or None
    
    def is_data_fresh(batsman: str, bowler: str, 
                     days: int = 7) -> bool
    # Check data age
    # Returns: True if less than N days old
    
    def get_all_players() -> Tuple[List[str], List[str]]
    # Get unique players
    # Returns: (batsmen_list, bowlers_list)
    
    def close()
    # Close connection
```

### Scraper Module

```python
class CricketScraper:
    
    def search_player_matches(batsman: str, 
                             bowler: Optional[str],
                             match_format: Optional[str]) -> List[Dict]
    # Search for matches
    # Returns: List of match dictionaries
    
    def validate_data(data: Dict) -> bool
    # Validate match data
    # Returns: True if valid
```

### Analysis Module

```python
class CricketAnalyzer:
    
    def __init__(data: Optional[pd.DataFrame] = None)
    # Initialize with data
    
    def calculate_h2h_metrics() -> Dict
    # Calculate all metrics
    # Returns: Dictionary with metrics
    
    def get_phase_analysis() -> Dict[str, Dict]
    # Analyze phases
    # Returns: Phase statistics
    
    def get_format_wise_stats() -> Dict[str, Dict]
    # Analyze by format
    # Returns: Format statistics
    
    def get_performance_trend() -> pd.DataFrame
    # Get historical trend
    # Returns: Trend DataFrame
    
    def generate_report() -> str
    # Generate text report
    # Returns: Formatted report string
```

---

## Error Handling

### Error Hierarchy

```python
try:
    # Database operations
    result = db.insert_match_data(data)
except sqlite3.Error as e:
    logger.error(f"Database error: {e}")
    st.error("Database operation failed")
except Exception as e:
    logger.error(f"Unexpected error: {e}")
    st.error("An unexpected error occurred")
```

### Error Types

| Error Type | Handling | Recovery |
|-----------|----------|----------|
| **SQLite Error** | Log + UI message | Retry or fallback |
| **Network Error** | Log + UI message | Retry with backoff |
| **Validation Error** | Log + skip record | Continue with valid data |
| **Parse Error** | Log + fallback | Use default values |

### Logging Strategy

```python
import logging

logger = logging.getLogger(__name__)

# Different levels
logger.debug("Detailed info")      # Development
logger.info("Important info")      # Events
logger.warning("Unusual event")    # Attention needed
logger.error("Error occurred")     # Problem
logger.critical("Critical issue")  # Fatal error
```

---

## Performance Considerations

### 1. Caching Strategy

**Multi-Level Caching:**
```
Application Cache (Streamlit - 1 hour)
           ↓
Database Cache (SQLite - 7 days)
           ↓
Web Source (Real-time)
```

### 2. Query Optimization

```python
# Good: Single query with filter
SELECT * FROM match_data WHERE batsman = ? AND bowler = ?

# Avoid: Multiple queries
SELECT * FROM match_data WHERE batsman = ?
SELECT * FROM match_data WHERE bowler = ?
```

### 3. Index Strategy

```python
# Indices on frequently queried columns
CREATE UNIQUE INDEX idx_player_combination 
ON match_data(batsman, bowler, match_format)
```

### 4. Data Volume Management

```python
# Auto-clear old data (30+ days)
DELETE FROM match_data WHERE created_at < ?

# Limit chart data
MAX_RECORDS_FOR_CHART = 500
```

### Performance Metrics

| Operation | Target | Typical |
|-----------|--------|---------|
| DB Query | <100ms | ~50ms |
| Data Processing | <500ms | ~200ms |
| Dashboard Load | <2s | ~1.5s |
| Chart Render | <1s | ~500ms |

---

## Security Measures

### 1. Input Validation

```python
# Validate all user inputs
def validate_player_name(name: str) -> bool:
    if not name or len(name) > 100:
        return False
    if not any(c.isalpha() for c in name):
        return False
    return True
```

### 2. SQL Injection Prevention

```python
# Use parameterized queries
cursor.execute(
    'SELECT * FROM match_data WHERE batsman = ?',
    (batsman,)  # Parameter separately
)

# Never do this:
# cursor.execute(f'SELECT * FROM match_data WHERE batsman = {batsman}')
```

### 3. Data Validation

```python
# Validate data before storage
required_fields = ['match_id', 'batsman', 'bowler', 'runs', ...]
if not all(field in data for field in required_fields):
    raise ValueError("Missing required fields")
```

### 4. Error Message Handling

```python
# Don't expose sensitive information
try:
    result = risky_operation()
except Exception as e:
    logger.error(f"Internal error: {e}")  # Log details
    st.error("Operation failed")           # Generic message
```

---

## Scalability

### Horizontal Scalability

**Current**: Single-user, single-machine
**Future**: Multi-user, distributed

```python
# Current architecture
Single SQLite ← Single User

# Scalable architecture
PostgreSQL ← Multiple Users (via API)
   ↓
Caching Layer (Redis)
   ↓
Web API (FastAPI)
```

### Data Volume Scaling

| Scenario | Current | Scalable |
|----------|---------|----------|
| Matches | 10,000 | 1,000,000 |
| Players | 100 | 10,000 |
| Daily Growth | 100 | 10,000 |

### Optimization Strategies

1. **Database Partitioning**: Partition by date
2. **Caching**: Redis for hot data
3. **Async Processing**: Background jobs
4. **API Optimization**: Pagination, filtering

---

## Testing Strategy

### Unit Testing

```python
# Test individual components
def test_calculate_strike_rate():
    analyzer = CricketAnalyzer(test_data)
    sr = analyzer._calculate_strike_rate()
    assert sr == expected_value

def test_validate_match_data():
    is_valid, errors = ValidationUtils.validate_match_data(test_data)
    assert is_valid == True
```

### Integration Testing

```python
# Test component interactions
def test_database_scraper_flow():
    scraper = CricketScraper()
    data = scraper.search_player_matches("Batsman", "Bowler")
    db = CricketDatabase()
    db.insert_match_data(data)
    retrieved = db.get_h2h_data("Batsman", "Bowler")
    assert len(retrieved) > 0
```

### End-to-End Testing

```python
# Test complete workflows
def test_dashboard_workflow():
    1. Select players
    2. Load data
    3. Generate analysis
    4. Display visualizations
    5. Export report
    # Assert all steps complete successfully
```

---

## Deployment Architecture

### Development Environment

```
Local Machine
    ├─ Python 3.8+
    ├─ Virtual Environment
    ├─ SQLite Database
    └─ Streamlit Server (localhost:8501)
```

### Production Environment (Future)

```
Web Server
    ├─ Nginx (Load Balancer)
    ├─ API Server (FastAPI)
    ├─ PostgreSQL (Database)
    ├─ Redis (Cache)
    └─ Streamlit UI (Docker)
```

---

## Configuration Management

### Environment-Specific Config

```python
# config.py
if DEBUG_MODE:
    LOG_LEVEL = "DEBUG"
    GENERATE_SAMPLE_DATA = True
else:
    LOG_LEVEL = "INFO"
    GENERATE_SAMPLE_DATA = False
```

### Feature Flags

```python
ENABLE_REAL_TIME_DATA = False  # Enable in production
ENABLE_PREDICTIONS = False     # Enable when model ready
ENABLE_USER_ACCOUNTS = False   # Enable for multi-user
```

---

## Documentation Standards

### Code Documentation

```python
def calculate_metric(data: List[float]) -> float:
    """
    Calculate metric from data.
    
    Args:
        data: List of values to process
        
    Returns:
        Calculated metric value
        
    Raises:
        ValueError: If data is empty
        
    Example:
        >>> result = calculate_metric([1, 2, 3])
        >>> print(result)
        2.0
    """
    pass
```

### Module Documentation

```python
"""
Module Name - Brief Description
Longer description of module purpose, responsibilities,
and usage patterns.

Classes:
    ClassName: Description

Functions:
    function_name: Description

Example:
    >>> from module import ClassName
    >>> instance = ClassName()
"""
```

---

**Document Version**: 1.0  
**Last Updated**: April 2026
