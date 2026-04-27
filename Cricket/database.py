"""
Database Module - SQLite Caching and Data Management
Handles all database operations for player data storage and retrieval.
"""

import sqlite3
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple
import pandas as pd


class CricketDatabase:
    """Manages SQLite database for caching cricket player data"""

    def __init__(self, db_path: str = "players.db"):
        """
        Initialize database connection and create tables if they don't exist.
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self.connection = None
        self.init_database()

    def init_database(self):
        """Create database and tables if they don't exist"""
        try:
            self.connection = sqlite3.connect(self.db_path)
            cursor = self.connection.cursor()

            # Create match data table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS match_data (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    match_id TEXT NOT NULL,
                    batsman TEXT NOT NULL,
                    bowler TEXT NOT NULL,
                    runs INTEGER DEFAULT 0,
                    balls INTEGER DEFAULT 0,
                    dismissal INTEGER DEFAULT 0,
                    fours INTEGER DEFAULT 0,
                    sixes INTEGER DEFAULT 0,
                    match_format TEXT DEFAULT 'Unknown',
                    date TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(match_id, batsman, bowler)
                )
            ''')

            # Create player stats cache table (for quick lookups)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS player_stats_cache (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    batsman TEXT NOT NULL,
                    bowler TEXT NOT NULL,
                    match_format TEXT DEFAULT 'All',
                    total_runs INTEGER DEFAULT 0,
                    total_balls INTEGER DEFAULT 0,
                    total_dismissals INTEGER DEFAULT 0,
                    total_fours INTEGER DEFAULT 0,
                    total_sixes INTEGER DEFAULT 0,
                    matches_played INTEGER DEFAULT 0,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(batsman, bowler, match_format)
                )
            ''')

            self.connection.commit()
            print("✓ Database initialized successfully")
        except sqlite3.Error as e:
            print(f"✗ Database error: {e}")

    def insert_match_data(self, match_data: List[Dict]) -> bool:
        """
        Insert match data into database.
        
        Args:
            match_data: List of dictionaries containing match information
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            cursor = self.connection.cursor()
            for data in match_data:
                cursor.execute('''
                    INSERT OR REPLACE INTO match_data 
                    (match_id, batsman, bowler, runs, balls, dismissal, 
                     fours, sixes, match_format, date)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    data.get('match_id', ''),
                    data.get('batsman', ''),
                    data.get('bowler', ''),
                    data.get('runs', 0),
                    data.get('balls', 0),
                    data.get('dismissal', 0),
                    data.get('fours', 0),
                    data.get('sixes', 0),
                    data.get('match_format', 'Unknown'),
                    data.get('date', datetime.now().isoformat())
                ))
            self.connection.commit()
            return True
        except sqlite3.Error as e:
            print(f"✗ Error inserting data: {e}")
            return False

    def get_h2h_data(self, batsman: str, bowler: str, 
                     match_format: Optional[str] = None) -> Optional[pd.DataFrame]:
        """
        Retrieve head-to-head data for a batsman vs bowler.
        
        Args:
            batsman: Batsman name
            bowler: Bowler name
            match_format: Optional format filter (T20/ODI/Test/All)
            
        Returns:
            pd.DataFrame or None if no data exists
        """
        try:
            query = '''
                SELECT * FROM match_data 
                WHERE batsman = ? AND bowler = ?
            '''
            params = [batsman, bowler]

            if match_format and match_format != 'All':
                query += ' AND match_format = ?'
                params.append(match_format)

            query += ' ORDER BY date DESC'

            df = pd.read_sql_query(query, self.connection, params=params)
            return df if len(df) > 0 else None
        except Exception as e:
            print(f"✗ Error retrieving H2H data: {e}")
            return None

    def is_data_fresh(self, batsman: str, bowler: str, 
                     days: int = 7) -> bool:
        """
        Check if data for batsman vs bowler is fresh (not older than specified days).
        
        Args:
            batsman: Batsman name
            bowler: Bowler name
            days: Number of days to consider as fresh
            
        Returns:
            bool: True if data is fresh or doesn't exist, False if stale
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute('''
                SELECT MAX(created_at) FROM match_data 
                WHERE batsman = ? AND bowler = ?
            ''', (batsman, bowler))

            result = cursor.fetchone()
            if result[0] is None:
                return True  # No data exists, consider fresh

            last_updated = datetime.fromisoformat(result[0])
            days_old = (datetime.now() - last_updated).days

            return days_old <= days
        except Exception as e:
            print(f"✗ Error checking data freshness: {e}")
            return True

    def get_all_players(self) -> Tuple[List[str], List[str]]:
        """
        Get unique list of all batsmen and bowlers in database.
        
        Returns:
            Tuple of (batsmen_list, bowlers_list)
        """
        try:
            cursor = self.connection.cursor()

            cursor.execute('SELECT DISTINCT batsman FROM match_data ORDER BY batsman')
            batsmen = [row[0] for row in cursor.fetchall()]

            cursor.execute('SELECT DISTINCT bowler FROM match_data ORDER BY bowler')
            bowlers = [row[0] for row in cursor.fetchall()]

            return batsmen, bowlers
        except Exception as e:
            print(f"✗ Error retrieving players: {e}")
            return [], []

    def update_stats_cache(self, batsman: str, bowler: str, 
                          match_format: str = 'All'):
        """
        Update the player stats cache table with aggregated statistics.
        
        Args:
            batsman: Batsman name
            bowler: Bowler name
            match_format: Match format for stats
        """
        try:
            cursor = self.connection.cursor()

            query = '''
                SELECT 
                    SUM(runs) as total_runs,
                    SUM(balls) as total_balls,
                    SUM(dismissal) as total_dismissals,
                    SUM(fours) as total_fours,
                    SUM(sixes) as total_sixes,
                    COUNT(*) as matches_played
                FROM match_data
                WHERE batsman = ? AND bowler = ?
            '''
            params = [batsman, bowler]

            if match_format != 'All':
                query += ' AND match_format = ?'
                params.append(match_format)

            cursor.execute(query, params)
            stats = cursor.fetchone()

            if stats and stats[0] is not None:
                cursor.execute('''
                    INSERT OR REPLACE INTO player_stats_cache
                    (batsman, bowler, match_format, total_runs, total_balls,
                     total_dismissals, total_fours, total_sixes, matches_played)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (batsman, bowler, match_format, stats[0], stats[1], 
                      stats[2], stats[3], stats[4], stats[5]))

                self.connection.commit()
        except Exception as e:
            print(f"✗ Error updating stats cache: {e}")

    def clear_old_cache(self, days: int = 30):
        """
        Delete cached data older than specified days.
        
        Args:
            days: Age threshold in days
        """
        try:
            cursor = self.connection.cursor()
            cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()

            cursor.execute('''
                DELETE FROM match_data WHERE created_at < ?
            ''', (cutoff_date,))

            self.connection.commit()
            deleted = cursor.rowcount
            print(f"✓ Cleared {deleted} old records from cache")
        except Exception as e:
            print(f"✗ Error clearing cache: {e}")

    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("✓ Database connection closed")

    def __enter__(self):
        """Context manager entry"""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()


# Database schema documentation
SCHEMA_DOCUMENTATION = """
DATABASE SCHEMA DOCUMENTATION
==============================

1. match_data TABLE
   ├─ id (INTEGER PRIMARY KEY): Unique record ID
   ├─ match_id (TEXT): Unique match identifier
   ├─ batsman (TEXT): Batsman name
   ├─ bowler (TEXT): Bowler name
   ├─ runs (INTEGER): Runs scored in this match
   ├─ balls (INTEGER): Balls faced in this match
   ├─ dismissal (INTEGER): 0=not out, 1=dismissed
   ├─ fours (INTEGER): Number of boundaries (4s)
   ├─ sixes (INTEGER): Number of sixes (6s)
   ├─ match_format (TEXT): T20/ODI/Test
   ├─ date (TEXT): Match date (ISO format)
   └─ created_at (TIMESTAMP): Record creation timestamp

2. player_stats_cache TABLE
   ├─ id (INTEGER PRIMARY KEY): Unique record ID
   ├─ batsman (TEXT): Batsman name
   ├─ bowler (TEXT): Bowler name
   ├─ match_format (TEXT): T20/ODI/Test/All
   ├─ total_runs (INTEGER): Cumulative runs
   ├─ total_balls (INTEGER): Cumulative balls faced
   ├─ total_dismissals (INTEGER): Cumulative dismissals
   ├─ total_fours (INTEGER): Cumulative fours
   ├─ total_sixes (INTEGER): Cumulative sixes
   ├─ matches_played (INTEGER): Number of matches
   └─ last_updated (TIMESTAMP): Cache update time
"""
