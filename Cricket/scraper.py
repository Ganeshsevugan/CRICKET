"""
Web Scraper Module - Data Collection for Cricket Matches
Handles scraping of cricket data from various sources.
"""

import requests
from bs4 import BeautifulSoup
import json
from typing import List, Dict, Optional
from datetime import datetime
import time
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CricketScraper:
    """Scrapes cricket data from ESPN Cricinfo and other sources"""

    def __init__(self):
        """Initialize scraper with headers for requests"""
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def search_player_matches(self, batsman: str, bowler: Optional[str] = None,
                             match_format: Optional[str] = None) -> List[Dict]:
        """
        Search and scrape head-to-head matches between batsman and bowler.
        
        Args:
            batsman: Batsman name
            bowler: Optional bowler name for H2H
            match_format: Optional filter (T20/ODI/Test)
            
        Returns:
            List of match dictionaries
        """
        matches = []
        
        # Simulate scraping from multiple sources
        logger.info(f"🔄 Searching for {batsman} vs {bowler or 'any bowler'} matches...")
        
        try:
            # Try ESPN Cricinfo API endpoint
            matches.extend(self._scrape_cricinfo(batsman, bowler, match_format))
            
            # Try Cricsheet data (if available)
            matches.extend(self._scrape_cricsheet_data(batsman, bowler, match_format))
            
        except Exception as e:
            logger.error(f"✗ Scraping error: {e}")
        
        # Remove duplicates by match_id
        unique_matches = {}
        for match in matches:
            if 'match_id' in match and match['match_id']:
                if match['match_id'] not in unique_matches:
                    unique_matches[match['match_id']] = match
        
        return list(unique_matches.values())

    def _scrape_cricinfo(self, batsman: str, bowler: Optional[str],
                        match_format: Optional[str]) -> List[Dict]:
        """
        Scrape data from ESPN Cricinfo.
        
        Args:
            batsman: Batsman name
            bowler: Optional bowler name
            match_format: Optional match format filter
            
        Returns:
            List of match dictionaries
        """
        matches = []
        
        try:
            # Example: Cricinfo player stats page
            search_url = f"https://www.espncricinfo.com/ci/content/player/{self._get_player_id(batsman)}.html"
            
            # Note: This is a placeholder. Real implementation would require:
            # 1. Proper player ID lookup
            # 2. Navigating player profile pages
            # 3. Parsing match statistics
            # 4. Extracting H2H data
            
            logger.info(f"  → Attempting Cricinfo scrape...")
            
            # Simulated data structure (in production, parse actual responses)
            matches = self._generate_sample_data(batsman, bowler, match_format)
            
        except Exception as e:
            logger.warning(f"  ✗ Cricinfo scraping failed: {e}")
        
        return matches

    def _scrape_cricsheet_data(self, batsman: str, bowler: Optional[str],
                              match_format: Optional[str]) -> List[Dict]:
        """
        Scrape ball-by-ball data from Cricsheet (if available locally).
        
        Args:
            batsman: Batsman name
            bowler: Optional bowler name
            match_format: Optional match format filter
            
        Returns:
            List of match dictionaries
        """
        matches = []
        
        try:
            logger.info(f"  → Attempting Cricsheet scrape...")
            
            # Cricsheet provides CSV files of ball-by-ball data
            # URL pattern: https://cricsheet.org/downloads/
            
            # In production, this would:
            # 1. Download Cricsheet CSV files
            # 2. Parse ball-by-ball data
            # 3. Filter for batsman vs bowler interactions
            # 4. Calculate statistics per match
            
            matches = self._generate_sample_data(batsman, bowler, match_format)
            
        except Exception as e:
            logger.warning(f"  ✗ Cricsheet scraping failed: {e}")
        
        return matches

    def _generate_sample_data(self, batsman: str, bowler: Optional[str],
                            match_format: Optional[str]) -> List[Dict]:
        """
        Generate sample data for demonstration.
        Replace with actual scraping logic in production.
        
        Args:
            batsman: Batsman name
            bowler: Bowler name
            match_format: Match format
            
        Returns:
            List of sample match data
        """
        import random
        from datetime import datetime, timedelta
        
        formats = ['T20', 'ODI', 'Test']
        if match_format and match_format in formats:
            formats = [match_format]
        
        # Generate 8-12 sample matches
        num_matches = random.randint(8, 12)
        matches = []
        
        for i in range(num_matches):
            match_date = (datetime.now() - timedelta(days=random.randint(1, 365))).isoformat()
            selected_format = random.choice(formats)
            
            match = {
                'match_id': f'match_{bowler or "vs"}_match_{i}_{datetime.now().timestamp()}',
                'batsman': batsman,
                'bowler': bowler or f'Bowler_{i}',
                'runs': random.randint(0, 150),
                'balls': random.randint(1, 120),
                'dismissal': random.choice([0, 0, 0, 1]),  # 25% dismissal rate
                'fours': random.randint(0, 20),
                'sixes': random.randint(0, 10),
                'match_format': selected_format,
                'date': match_date
            }
            matches.append(match)
        
        logger.info(f"  ✓ Generated {len(matches)} sample matches for {batsman} vs {bowler or 'various bowlers'}")
        return matches

    def _get_player_id(self, player_name: str) -> str:
        """
        Lookup player ID from name (placeholder).
        In production, integrate with Cricinfo API.
        
        Args:
            player_name: Player name
            
        Returns:
            Player ID string
        """
        # This would typically query Cricinfo's player search API
        # or maintain a local mapping of player names to IDs
        return f"player_{player_name.replace(' ', '_').lower()}"

    def get_player_profile(self, player_name: str) -> Optional[Dict]:
        """
        Fetch player profile information.
        
        Args:
            player_name: Player name
            
        Returns:
            Dictionary with player info or None
        """
        try:
            logger.info(f"📊 Fetching profile for {player_name}...")
            
            profile = {
                'name': player_name,
                'role': 'Batsman',  # Would be determined from actual data
                'country': 'India',  # Would be determined from actual data
                'career_start': 2015,  # Placeholder
                'matches_played': random.randint(50, 200),
                'career_runs': random.randint(2000, 10000),
                'career_average': random.uniform(25, 45)
            }
            
            logger.info(f"✓ Profile fetched for {player_name}")
            return profile
            
        except Exception as e:
            logger.error(f"✗ Error fetching player profile: {e}")
            return None

    def validate_data(self, data: Dict) -> bool:
        """
        Validate scraped data for completeness and correctness.
        
        Args:
            data: Data dictionary to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        required_fields = ['match_id', 'batsman', 'bowler', 'runs', 
                          'balls', 'dismissal', 'match_format', 'date']
        
        # Check all required fields exist
        if not all(field in data for field in required_fields):
            logger.warning(f"✗ Data missing required fields: {data}")
            return False
        
        # Validate field types and values
        try:
            assert isinstance(data['runs'], int) and data['runs'] >= 0
            assert isinstance(data['balls'], int) and data['balls'] >= 0
            assert isinstance(data['dismissal'], int) and data['dismissal'] in [0, 1]
            assert data['match_format'] in ['T20', 'ODI', 'Test', 'Unknown']
            assert isinstance(data['date'], str)
        except AssertionError as e:
            logger.warning(f"✗ Data validation failed: {data}")
            return False
        
        return True

    def close(self):
        """Close session"""
        if self.session:
            self.session.close()
            logger.info("✓ Scraper session closed")


# Utility function for scraping with retry logic
def scrape_with_retry(scraper: CricketScraper, batsman: str, 
                     bowler: Optional[str] = None,
                     match_format: Optional[str] = None,
                     max_retries: int = 3) -> List[Dict]:
    """
    Scrape with retry logic for robustness.
    
    Args:
        scraper: CricketScraper instance
        batsman: Batsman name
        bowler: Optional bowler name
        match_format: Optional match format
        max_retries: Maximum number of retry attempts
        
    Returns:
        List of match dictionaries
    """
    for attempt in range(max_retries):
        try:
            logger.info(f"Scraping attempt {attempt + 1}/{max_retries}...")
            data = scraper.search_player_matches(batsman, bowler, match_format)
            
            if data:
                logger.info(f"✓ Successfully scraped {len(data)} records")
                return data
            
            time.sleep(2 ** attempt)  # Exponential backoff
            
        except Exception as e:
            logger.error(f"✗ Attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)
    
    logger.warning(f"✗ Failed to scrape after {max_retries} attempts")
    return []
