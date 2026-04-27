"""
Initialization Script - Setup and Database Seeding
Run this script to initialize the application with sample data
"""

import sys
from datetime import datetime, timedelta
import random
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

try:
    from database import CricketDatabase
    from config import SAMPLE_BATSMEN, SAMPLE_BOWLERS, MATCH_FORMATS
except ImportError as e:
    logger.error(f"Failed to import modules: {e}")
    sys.exit(1)


def generate_sample_matches(batsman: str, bowler: str, 
                           num_matches: int = 10) -> list:
    """
    Generate sample match data.
    
    Args:
        batsman: Batsman name
        bowler: Bowler name
        num_matches: Number of matches to generate
        
    Returns:
        List of match dictionaries
    """
    matches = []
    
    for i in range(num_matches):
        # Realistic match data generation
        match_format = random.choice(['T20', 'ODI', 'Test', 'T20'])  # T20 more common
        
        # Determine typical match duration based on format
        if match_format == 'T20':
            max_balls = random.randint(60, 120)
        elif match_format == 'ODI':
            max_balls = random.randint(100, 300)
        else:  # Test
            max_balls = random.randint(200, 500)
        
        balls = random.randint(1, max_balls)
        
        # Realistic run distribution
        if match_format == 'T20':
            runs = random.randint(0, min(150, balls // 2))
        elif match_format == 'ODI':
            runs = random.randint(0, min(250, balls // 2))
        else:  # Test
            runs = random.randint(0, min(400, balls // 3))
        
        # Boundaries (more common in shorter formats)
        if match_format == 'T20':
            fours = random.randint(0, min(balls // 10, 20))
            sixes = random.randint(0, min(balls // 15, 10))
        elif match_format == 'ODI':
            fours = random.randint(0, min(balls // 15, 25))
            sixes = random.randint(0, min(balls // 20, 5))
        else:  # Test
            fours = random.randint(0, min(balls // 20, 30))
            sixes = random.randint(0, 3)
        
        # Dismissal (lower rate in Tests)
        if match_format == 'Test':
            dismissal = random.choice([0, 0, 0, 0, 1])  # 20% dismissal rate
        else:
            dismissal = random.choice([0, 0, 0, 1])  # 25% dismissal rate
        
        # Date spread over past year
        days_ago = random.randint(1, 365)
        match_date = (datetime.now() - timedelta(days=days_ago)).isoformat()
        
        match = {
            'match_id': f'match_{i}_{batsman}_{bowler}_{datetime.now().timestamp()}',
            'batsman': batsman,
            'bowler': bowler,
            'runs': runs,
            'balls': balls,
            'dismissal': dismissal,
            'fours': fours,
            'sixes': sixes,
            'match_format': match_format,
            'date': match_date
        }
        
        matches.append(match)
    
    return matches


def seed_database(db: CricketDatabase):
    """
    Seed database with sample data.
    
    Args:
        db: CricketDatabase instance
    """
    logger.info("=" * 60)
    logger.info("🌱 CRICKET ANALYZER - DATABASE SEEDING")
    logger.info("=" * 60)
    
    try:
        # Generate random combinations of batsmen and bowlers
        total_matches_inserted = 0
        
        # Create 5-7 random combinations
        num_combinations = random.randint(5, 7)
        
        logger.info(f"\n📊 Generating {num_combinations} batsman-bowler combinations...")
        
        for _ in range(num_combinations):
            batsman = random.choice(SAMPLE_BATSMEN)
            bowler = random.choice(SAMPLE_BOWLERS)
            
            # Avoid duplicate combinations
            if f"{batsman}_{bowler}" == f"{SAMPLE_BATSMEN[0]}_{SAMPLE_BOWLERS[0]}":
                continue
            
            # Generate 8-15 matches per combination
            num_matches = random.randint(8, 15)
            match_data = generate_sample_matches(batsman, bowler, num_matches)
            
            # Insert into database
            if db.insert_match_data(match_data):
                logger.info(f"  ✓ {batsman} vs {bowler}: {num_matches} matches inserted")
                db.update_stats_cache(batsman, bowler, 'T20')
                db.update_stats_cache(batsman, bowler, 'ODI')
                db.update_stats_cache(batsman, bowler, 'Test')
                total_matches_inserted += len(match_data)
            else:
                logger.warning(f"  ✗ Failed to insert data for {batsman} vs {bowler}")
        
        logger.info(f"\n✓ Total matches inserted: {total_matches_inserted}")
        
        # Get and display player statistics
        logger.info("\n📋 Player Summary:")
        logger.info("-" * 60)
        
        batsmen, bowlers = db.get_all_players()
        logger.info(f"  Total unique batsmen: {len(batsmen)}")
        logger.info(f"  Total unique bowlers: {len(bowlers)}")
        
        if batsmen:
            logger.info(f"\n  Batsmen in database:")
            for i, b in enumerate(batsmen[:10], 1):
                logger.info(f"    {i}. {b}")
            if len(batsmen) > 10:
                logger.info(f"    ... and {len(batsmen) - 10} more")
        
        if bowlers:
            logger.info(f"\n  Bowlers in database:")
            for i, b in enumerate(bowlers[:10], 1):
                logger.info(f"    {i}. {b}")
            if len(bowlers) > 10:
                logger.info(f"    ... and {len(bowlers) - 10} more")
        
        logger.info("\n" + "=" * 60)
        logger.info("✅ Database seeding completed successfully!")
        logger.info("=" * 60)
        logger.info("\n📌 Next Steps:")
        logger.info("  1. Run: streamlit run app.py")
        logger.info("  2. Select a batsman and bowler from the dropdowns")
        logger.info("  3. View the H2H analysis dashboard")
        logger.info("\n")
        
    except Exception as e:
        logger.error(f"\n✗ Error during seeding: {e}")
        raise


def clear_database(db: CricketDatabase):
    """
    Clear all data from database.
    
    Args:
        db: CricketDatabase instance
    """
    try:
        logger.warning("⚠️  Clearing all data from database...")
        db.clear_old_cache(days=0)
        logger.info("✓ Database cleared")
    except Exception as e:
        logger.error(f"✗ Error clearing database: {e}")


def main():
    """Main initialization function"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Initialize Cricket Analyzer Database"
    )
    parser.add_argument(
        '--clear',
        action='store_true',
        help='Clear all data from database'
    )
    parser.add_argument(
        '--reset',
        action='store_true',
        help='Clear and reseed database'
    )
    
    args = parser.parse_args()
    
    # Initialize database
    db = CricketDatabase("players.db")
    
    try:
        if args.clear:
            clear_database(db)
        elif args.reset:
            clear_database(db)
            seed_database(db)
        else:
            seed_database(db)
    
    except Exception as e:
        logger.error(f"Initialization failed: {e}")
        sys.exit(1)
    
    finally:
        db.close()


if __name__ == "__main__":
    main()
