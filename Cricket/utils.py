"""
Utility Module - Helper Functions and Utilities
Common functions used across the cricket analytics application
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import hashlib
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DateUtils:
    """Utility functions for date handling"""

    @staticmethod
    def get_date_range(days: int) -> Tuple[str, str]:
        """
        Get date range for the past N days.
        
        Args:
            days: Number of days back
            
        Returns:
            Tuple of (start_date, end_date) in ISO format
        """
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        return start_date.isoformat(), end_date.isoformat()

    @staticmethod
    def is_date_recent(date_str: str, days: int = 7) -> bool:
        """
        Check if a date is within the recent N days.
        
        Args:
            date_str: Date string in ISO format
            days: Number of days
            
        Returns:
            bool: True if date is recent
        """
        try:
            date = datetime.fromisoformat(date_str)
            days_old = (datetime.now() - date).days
            return days_old <= days
        except Exception:
            return False

    @staticmethod
    def format_date(date_obj: datetime, format_str: str = "%Y-%m-%d") -> str:
        """
        Format datetime object to string.
        
        Args:
            date_obj: Datetime object
            format_str: Format string
            
        Returns:
            Formatted date string
        """
        try:
            return date_obj.strftime(format_str)
        except Exception as e:
            logger.error(f"Error formatting date: {e}")
            return ""


class StringUtils:
    """Utility functions for string handling"""

    @staticmethod
    def normalize_name(name: str) -> str:
        """
        Normalize player name for consistency.
        
        Args:
            name: Player name
            
        Returns:
            Normalized name
        """
        return name.strip().title() if name else ""

    @staticmethod
    def generate_id(text: str) -> str:
        """
        Generate a hash-based ID from text.
        
        Args:
            text: Text to hash
            
        Returns:
            Hash ID (first 8 chars)
        """
        return hashlib.md5(text.encode()).hexdigest()[:8]

    @staticmethod
    def truncate_string(text: str, length: int = 50) -> str:
        """
        Truncate string to specified length.
        
        Args:
            text: Text to truncate
            length: Max length
            
        Returns:
            Truncated text with ellipsis
        """
        if len(text) <= length:
            return text
        return text[:length-3] + "..."

    @staticmethod
    def format_number(num: float, decimals: int = 2) -> str:
        """
        Format number with comma separators.
        
        Args:
            num: Number to format
            decimals: Decimal places
            
        Returns:
            Formatted number string
        """
        return f"{num:,.{decimals}f}"


class ValidationUtils:
    """Utility functions for data validation"""

    @staticmethod
    def validate_player_name(name: str) -> bool:
        """
        Validate player name format.
        
        Args:
            name: Player name
            
        Returns:
            bool: True if valid
        """
        if not name or len(name) < 2 or len(name) > 100:
            return False
        if not any(c.isalpha() for c in name):
            return False
        return True

    @staticmethod
    def validate_runs(runs: int) -> bool:
        """Validate runs value"""
        return isinstance(runs, int) and 0 <= runs <= 1000

    @staticmethod
    def validate_balls(balls: int) -> bool:
        """Validate balls value"""
        return isinstance(balls, int) and 0 <= balls <= 500

    @staticmethod
    def validate_dismissal(dismissal: int) -> bool:
        """Validate dismissal value (0 or 1)"""
        return dismissal in [0, 1]

    @staticmethod
    def validate_match_format(fmt: str) -> bool:
        """Validate match format"""
        return fmt in ["T20", "ODI", "Test", "Unknown", "All"]

    @staticmethod
    def validate_match_data(data: Dict) -> Tuple[bool, List[str]]:
        """
        Comprehensive validation of match data.
        
        Args:
            data: Match data dictionary
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []

        # Required fields
        required = ['batsman', 'bowler', 'runs', 'balls', 'match_format']
        for field in required:
            if field not in data:
                errors.append(f"Missing required field: {field}")

        # Player names
        if 'batsman' in data and not ValidationUtils.validate_player_name(data['batsman']):
            errors.append("Invalid batsman name")
        if 'bowler' in data and not ValidationUtils.validate_player_name(data['bowler']):
            errors.append("Invalid bowler name")

        # Numeric fields
        if 'runs' in data and not ValidationUtils.validate_runs(data['runs']):
            errors.append("Invalid runs value")
        if 'balls' in data and not ValidationUtils.validate_balls(data['balls']):
            errors.append("Invalid balls value")

        # Dismissal
        if 'dismissal' in data and not ValidationUtils.validate_dismissal(data['dismissal']):
            errors.append("Dismissal must be 0 or 1")

        # Format
        if 'match_format' in data and not ValidationUtils.validate_match_format(data['match_format']):
            errors.append("Invalid match format")

        return len(errors) == 0, errors


class StatisticsUtils:
    """Utility functions for statistical calculations"""

    @staticmethod
    def calculate_percentage(part: float, total: float) -> float:
        """Calculate percentage"""
        if total == 0:
            return 0.0
        return round((part / total) * 100, 2)

    @staticmethod
    def calculate_average(values: List[float]) -> float:
        """Calculate average"""
        if not values:
            return 0.0
        return round(sum(values) / len(values), 2)

    @staticmethod
    def calculate_standard_deviation(values: List[float]) -> float:
        """Calculate standard deviation"""
        if len(values) < 2:
            return 0.0
        
        mean = sum(values) / len(values)
        variance = sum((x - mean) ** 2 for x in values) / len(values)
        import math
        return round(math.sqrt(variance), 2)

    @staticmethod
    def get_percentile(values: List[float], percentile: int) -> float:
        """
        Calculate percentile value.
        
        Args:
            values: List of values
            percentile: Percentile (0-100)
            
        Returns:
            Percentile value
        """
        if not values or percentile < 0 or percentile > 100:
            return 0.0
        
        sorted_values = sorted(values)
        index = (percentile / 100) * (len(sorted_values) - 1)
        
        lower_idx = int(index)
        upper_idx = lower_idx + 1
        
        if upper_idx >= len(sorted_values):
            return sorted_values[lower_idx]
        
        lower_value = sorted_values[lower_idx]
        upper_value = sorted_values[upper_idx]
        
        return lower_value + (upper_value - lower_value) * (index - lower_idx)


class CricketUtils:
    """Cricket-specific utility functions"""

    @staticmethod
    def get_phase_name(over: int) -> str:
        """
        Get phase name based on over number.
        
        Args:
            over: Over number (1-indexed)
            
        Returns:
            Phase name
        """
        if over <= 6:
            return "Powerplay"
        elif over <= 15:
            return "Middle"
        else:
            return "Death"

    @staticmethod
    def categorize_score(runs: int, balls: int) -> str:
        """
        Categorize a batting performance.
        
        Args:
            runs: Runs scored
            balls: Balls faced
            
        Returns:
            Performance category
        """
        if balls == 0:
            return "No Play"
        
        sr = (runs / balls) * 100
        
        if runs == 0:
            return "Duck"
        elif runs <= 10:
            return "Slow Start"
        elif sr < 80:
            return "Cautious"
        elif sr < 100:
            return "Steady"
        elif sr < 130:
            return "Aggressive"
        else:
            return "Explosive"

    @staticmethod
    def get_dismissal_types() -> List[str]:
        """Get list of dismissal types"""
        return [
            "Bowled",
            "LBW",
            "Caught",
            "Stumped",
            "Run Out",
            "Hit Wicket",
            "Timed Out",
            "Handled Ball",
            "Obstructing Field",
            "Not Out"
        ]

    @staticmethod
    def estimate_match_duration(balls: int, format_type: str) -> str:
        """
        Estimate match duration in overs.
        
        Args:
            balls: Number of balls
            format_type: Match format (T20/ODI/Test)
            
        Returns:
            Estimated overs as string
        """
        overs = balls / 6
        return f"{int(overs)}.{int((overs % 1) * 6)}"


class ExportUtils:
    """Utility functions for data export"""

    @staticmethod
    def export_to_json(data: Dict) -> str:
        """Export data to JSON string"""
        try:
            return json.dumps(data, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error exporting to JSON: {e}")
            return ""

    @staticmethod
    def export_to_csv_string(data: List[Dict]) -> str:
        """
        Export list of dictionaries to CSV format.
        
        Args:
            data: List of dictionaries
            
        Returns:
            CSV formatted string
        """
        if not data:
            return ""
        
        try:
            import csv
            import io
            
            output = io.StringIO()
            writer = csv.DictWriter(output, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
            
            return output.getvalue()
        except Exception as e:
            logger.error(f"Error exporting to CSV: {e}")
            return ""

    @staticmethod
    def generate_report_header(batsman: str, bowler: str, 
                              match_format: str = "All") -> str:
        """
        Generate report header.
        
        Args:
            batsman: Batsman name
            bowler: Bowler name
            match_format: Match format
            
        Returns:
            Formatted header string
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        return f"""
╔══════════════════════════════════════════════════════════════╗
║         BATSMAN VS BOWLER HEAD-TO-HEAD ANALYSIS REPORT       ║
╚══════════════════════════════════════════════════════════════╝

📋 Report Details
  Batsman: {batsman}
  Bowler: {bowler}
  Format: {match_format}
  Generated: {timestamp}

"""


# Logging configuration helper
def configure_logging(level: str = "INFO", log_file: Optional[str] = None):
    """
    Configure logging for the application.
    
    Args:
        level: Logging level (DEBUG/INFO/WARNING/ERROR)
        log_file: Optional log file path
    """
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    if log_file:
        logging.basicConfig(
            level=getattr(logging, level),
            format=log_format,
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
    else:
        logging.basicConfig(
            level=getattr(logging, level),
            format=log_format
        )


# ═══════════════════════════════════════════════════════════════════════════════
# CONVENIENCE FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def normalize_name(name: str) -> str:
    """Quick access to normalize player name"""
    return StringUtils.normalize_name(name)

def validate_match_data(data: Dict) -> Tuple[bool, List[str]]:
    """Quick access to validate match data"""
    return ValidationUtils.validate_match_data(data)

def calculate_percentage(part: float, total: float) -> float:
    """Quick access to calculate percentage"""
    return StatisticsUtils.calculate_percentage(part, total)
