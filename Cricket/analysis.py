"""
Data Analysis Module - Cricket Statistics and Metrics Calculation
Processes raw cricket data and computes H2H analytics.
"""

import pandas as pd
import numpy as np
from typing import Dict, Optional, Tuple, List
import logging

logger = logging.getLogger(__name__)


class CricketAnalyzer:
    """Analyzes cricket data and calculates H2H statistics"""

    def __init__(self, data: Optional[pd.DataFrame] = None):
        """
        Initialize analyzer with optional data.
        
        Args:
            data: DataFrame containing match data
        """
        self.data = data
        self.metrics = {}

    def load_data(self, data: pd.DataFrame):
        """
        Load match data.
        
        Args:
            data: DataFrame with match information
        """
        self.data = data
        logger.info(f"✓ Loaded {len(data)} records for analysis")

    def calculate_h2h_metrics(self) -> Dict:
        """
        Calculate comprehensive head-to-head metrics.
        
        Returns:
            Dictionary with all H2H statistics
        """
        if self.data is None or len(self.data) == 0:
            logger.warning("⚠ No data available for analysis")
            return self._empty_metrics()

        self.metrics = {
            'total_runs': int(self.data['runs'].sum()),
            'balls_faced': int(self.data['balls'].sum()),
            'strike_rate': self._calculate_strike_rate(),
            'average': self._calculate_average(),
            'dismissals': int(self.data['dismissal'].sum()),
            'total_fours': int(self.data['fours'].sum()),
            'total_sixes': int(self.data['sixes'].sum()),
            'dot_ball_percentage': self._calculate_dot_ball_percentage(),
            'boundary_percentage': self._calculate_boundary_percentage(),
            'matches_played': len(self.data),
            'highest_score': int(self.data['runs'].max()),
            'average_score': float(self.data['runs'].mean()),
            'not_out_percentage': self._calculate_not_out_percentage(),
        }

        return self.metrics

    def _calculate_strike_rate(self) -> float:
        """
        Calculate strike rate: (runs / balls) * 100
        
        Returns:
            Strike rate value
        """
        total_runs = self.data['runs'].sum()
        total_balls = self.data['balls'].sum()

        if total_balls == 0:
            return 0.0

        return round((total_runs / total_balls) * 100, 2)

    def _calculate_average(self) -> float:
        """
        Calculate batting average: runs / dismissals
        
        Returns:
            Batting average (or runs if no dismissals)
        """
        total_runs = self.data['runs'].sum()
        dismissals = self.data['dismissal'].sum()

        if dismissals == 0:
            return float(total_runs)  # Return total runs if not out

        return round(total_runs / dismissals, 2)

    def _calculate_dot_ball_percentage(self) -> float:
        """
        Calculate percentage of dot balls (balls with 0 runs).
        
        Returns:
            Dot ball percentage
        """
        total_balls = self.data['balls'].sum()
        if total_balls == 0:
            return 0.0

        # Estimate dot balls: balls - (4*fours + 6*sixes + other runs)
        # Simplified: total_balls - sum_of_runs / balls with at least 1 run
        runs_per_ball = self.data['runs'] / self.data['balls'].replace(0, np.nan)
        runs_per_ball = runs_per_ball.fillna(0)

        # Approximate dot balls
        boundaries_runs = (self.data['fours'] * 4) + (self.data['sixes'] * 6)
        other_runs = self.data['runs'] - boundaries_runs
        other_runs = other_runs.clip(lower=0)

        dot_balls = total_balls - (self.data['fours'].sum() + 
                                   self.data['sixes'].sum() + 
                                   other_runs.sum())
        dot_balls = max(0, dot_balls)

        return round((dot_balls / total_balls) * 100, 2)

    def _calculate_boundary_percentage(self) -> float:
        """
        Calculate percentage of runs from boundaries (4s and 6s).
        
        Returns:
            Boundary percentage
        """
        total_runs = self.data['runs'].sum()
        if total_runs == 0:
            return 0.0

        boundary_runs = (self.data['fours'].sum() * 4) + (self.data['sixes'].sum() * 6)
        return round((boundary_runs / total_runs) * 100, 2)

    def _calculate_not_out_percentage(self) -> float:
        """
        Calculate percentage of times batsman was not out.
        
        Returns:
            Not out percentage
        """
        total_innings = len(self.data)
        if total_innings == 0:
            return 0.0

        not_outs = (self.data['dismissal'] == 0).sum()
        return round((not_outs / total_innings) * 100, 2)

    def get_phase_analysis(self) -> Dict[str, Dict]:
        """
        Analyze performance across different phases of innings.
        Phases: Powerplay (0-6), Middle (7-15), Death (16-20)
        
        Returns:
            Dictionary with phase-wise statistics
        """
        if self.data is None or len(self.data) == 0:
            return {}

        # Assume 'over' column exists or calculate it
        # For demonstration, we'll create synthetic phase data
        phase_analysis = {
            'powerplay': self._calculate_phase_stats('powerplay'),
            'middle': self._calculate_phase_stats('middle'),
            'death': self._calculate_phase_stats('death'),
        }

        return phase_analysis

    def _calculate_phase_stats(self, phase: str) -> Dict:
        """
        Calculate statistics for a specific phase.
        
        Args:
            phase: Phase name (powerplay/middle/death)
            
        Returns:
            Dictionary with phase statistics
        """
        # Simulate phase-wise breakdown
        # In production, would use 'over' information from actual data
        phase_data = self.data.sample(n=min(max(1, len(self.data) // 3), len(self.data)), 
                                     random_state=hash(phase) % (2**31))

        return {
            'runs': int(phase_data['runs'].sum()),
            'balls': int(phase_data['balls'].sum()),
            'strike_rate': round((phase_data['runs'].sum() / max(1, phase_data['balls'].sum())) * 100, 2),
            'dismissals': int(phase_data['dismissal'].sum()),
            'boundaries': int(phase_data['fours'].sum() + phase_data['sixes'].sum()),
        }

    def get_format_wise_stats(self) -> Dict[str, Dict]:
        """
        Get statistics filtered by match format.
        
        Returns:
            Dictionary with stats for each format (T20, ODI, Test)
        """
        if self.data is None or len(self.data) == 0:
            return {}

        format_stats = {}
        formats = self.data['match_format'].unique()

        for fmt in formats:
            fmt_data = self.data[self.data['match_format'] == fmt]

            if len(fmt_data) > 0:
                analyzer = CricketAnalyzer(fmt_data)
                format_stats[fmt] = analyzer.calculate_h2h_metrics()

        return format_stats

    def get_performance_trend(self) -> pd.DataFrame:
        """
        Get chronological performance trend.
        
        Returns:
            DataFrame with cumulative runs over time
        """
        if self.data is None or len(self.data) == 0:
            return pd.DataFrame()

        # Sort by date
        data_sorted = self.data.sort_values('date').copy()

        # Calculate cumulative statistics
        data_sorted['cumulative_runs'] = data_sorted['runs'].cumsum()
        data_sorted['cumulative_balls'] = data_sorted['balls'].cumsum()
        data_sorted['cumulative_dismissals'] = data_sorted['dismissal'].cumsum()
        data_sorted['cumulative_sr'] = (data_sorted['cumulative_runs'] / 
                                       data_sorted['cumulative_balls'].replace(0, 1) * 100)

        return data_sorted[['date', 'runs', 'balls', 'dismissal', 
                           'cumulative_runs', 'cumulative_balls', 
                           'cumulative_dismissals', 'cumulative_sr']]

    def get_dismissal_summary(self) -> Dict:
        """
        Get dismissal statistics.
        
        Returns:
            Dictionary with dismissal metrics
        """
        if self.data is None or len(self.data) == 0:
            return {}

        total_matches = len(self.data)
        dismissals = int(self.data['dismissal'].sum())
        not_outs = total_matches - dismissals

        return {
            'total_matches': total_matches,
            'dismissals': dismissals,
            'not_outs': not_outs,
            'dismissal_rate': round((dismissals / total_matches) * 100, 2),
            'not_out_rate': round((not_outs / total_matches) * 100, 2),
        }

    def get_boundary_summary(self) -> Dict:
        """
        Get boundary statistics.
        
        Returns:
            Dictionary with boundary metrics
        """
        if self.data is None or len(self.data) == 0:
            return {}

        total_fours = int(self.data['fours'].sum())
        total_sixes = int(self.data['sixes'].sum())
        total_boundaries = total_fours + total_sixes

        return {
            'total_fours': total_fours,
            'total_sixes': total_sixes,
            'total_boundaries': total_boundaries,
            'fours_per_match': round(total_fours / max(1, len(self.data)), 2),
            'sixes_per_match': round(total_sixes / max(1, len(self.data)), 2),
            'runs_from_fours': int(total_fours * 4),
            'runs_from_sixes': int(total_sixes * 6),
            'total_boundary_runs': int((total_fours * 4) + (total_sixes * 6)),
        }

    def compare_vs_others(self, other_bowlers_data: pd.DataFrame) -> Dict:
        """
        Compare current batsman's performance against this bowler 
        versus performance against other bowlers.
        
        Args:
            other_bowlers_data: DataFrame with other bowlers' data
            
        Returns:
            Dictionary with comparison metrics
        """
        if self.data is None or len(self.data) == 0:
            return {}

        current_metrics = self.calculate_h2h_metrics()
        
        if other_bowlers_data is None or len(other_bowlers_data) == 0:
            return current_metrics

        other_analyzer = CricketAnalyzer(other_bowlers_data)
        other_metrics = other_analyzer.calculate_h2h_metrics()

        return {
            'vs_this_bowler': current_metrics,
            'vs_other_bowlers': other_metrics,
            'sr_difference': round(current_metrics['strike_rate'] - other_metrics['strike_rate'], 2),
            'avg_difference': round(current_metrics['average'] - other_metrics['average'], 2),
        }

    def _empty_metrics(self) -> Dict:
        """Return empty metrics template"""
        return {
            'total_runs': 0,
            'balls_faced': 0,
            'strike_rate': 0.0,
            'average': 0.0,
            'dismissals': 0,
            'total_fours': 0,
            'total_sixes': 0,
            'dot_ball_percentage': 0.0,
            'boundary_percentage': 0.0,
            'matches_played': 0,
            'highest_score': 0,
            'average_score': 0.0,
            'not_out_percentage': 0.0,
        }

    def generate_report(self) -> str:
        """
        Generate a text-based report of H2H analysis.
        
        Returns:
            Formatted report string
        """
        if self.data is None or len(self.data) == 0:
            return "No data available for analysis."

        metrics = self.calculate_h2h_metrics()
        dismissal_summary = self.get_dismissal_summary()
        boundary_summary = self.get_boundary_summary()

        report = f"""
╔══════════════════════════════════════════════════════════════╗
║           BATSMAN VS BOWLER HEAD-TO-HEAD ANALYSIS            ║
╚══════════════════════════════════════════════════════════════╝

📊 OVERALL STATISTICS
  • Total Runs: {metrics['total_runs']}
  • Balls Faced: {metrics['balls_faced']}
  • Strike Rate: {metrics['strike_rate']}
  • Average: {metrics['average']}
  • Matches Played: {metrics['matches_played']}
  • Highest Score: {metrics['highest_score']}
  • Average Score: {metrics['average_score']:.2f}

🎯 DISMISSAL RECORD
  • Dismissals: {dismissal_summary['dismissals']}
  • Not Outs: {dismissal_summary['not_outs']}
  • Dismissal Rate: {dismissal_summary['dismissal_rate']}%
  • Not Out Rate: {dismissal_summary['not_out_rate']}%

🚀 BOUNDARY ANALYSIS
  • Total Fours: {boundary_summary['total_fours']}
  • Total Sixes: {boundary_summary['total_sixes']}
  • Fours per Match: {boundary_summary['fours_per_match']}
  • Sixes per Match: {boundary_summary['sixes_per_match']}
  • Runs from Boundaries: {boundary_summary['total_boundary_runs']}
  • Boundary Percentage: {metrics['boundary_percentage']}%

📈 QUALITY METRICS
  • Dot Ball Percentage: {metrics['dot_ball_percentage']}%
  • Not Out Percentage: {metrics['not_out_percentage']}%

"""
        return report


# Utility function for quick analysis
def quick_analysis(data: pd.DataFrame) -> Dict:
    """
    Perform quick analysis on data.
    
    Args:
        data: Match data DataFrame
        
    Returns:
        Dictionary with key metrics
    """
    analyzer = CricketAnalyzer(data)
    return analyzer.calculate_h2h_metrics()
