"""
Streamlit Dashboard - Batsman vs Bowler Head-to-Head Analyzer
Main application for interactive cricket analytics visualization
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime
import time

from database import CricketDatabase
from scraper import CricketScraper, scrape_with_retry
from analysis import CricketAnalyzer

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════

st.set_page_config(
    page_title="Cricket H2H Analyzer",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ═══════════════════════════════════════════════════════════════════════════════
# CUSTOM STYLING
# ═══════════════════════════════════════════════════════════════════════════════

st.markdown("""
    <style>
    .header {
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 20px;
    }
    .stat-box {
        background: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #667eea;
        margin: 10px 0;
    }
    .metric-value {
        font-size: 32px;
        font-weight: bold;
        color: #667eea;
    }
    .metric-label {
        font-size: 14px;
        color: #666;
        margin-top: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# SIDEBAR CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════

with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    
    # Initialize database
    db = CricketDatabase("players.db")
    
    # Get available players from database
    batsmen, bowlers = db.get_all_players()
    
    # Add sample players if database is empty
    if not batsmen:
        batsmen = ["Virat Kohli", "Rohit Sharma", "Babar Azam", "Joe Root", "Steve Smith"]
    if not bowlers:
        bowlers = ["Jasprit Bumrah", "Pat Cummins", "Kagiso Rabada", "Trent Boult", "Yuzvendra Chahal"]
    
    # Player selection
    st.markdown("### 🏏 Select Players")
    batsman = st.selectbox(
        "Batsman",
        options=batsmen,
        index=0,
        help="Select the batsman for analysis"
    )
    
    bowler = st.selectbox(
        "Bowler",
        options=bowlers,
        index=0,
        help="Select the bowler for analysis"
    )
    
    # Match format filter
    st.markdown("### 📋 Match Format")
    match_format = st.radio(
        "Select format",
        options=["All", "T20", "ODI", "Test"],
        horizontal=True,
        help="Filter data by match format"
    )
    
    # Data refresh options
    st.markdown("### 🔄 Data Management")
    col1, col2 = st.columns(2)
    
    with col1:
        force_refresh = st.checkbox(
            "Force Refresh",
            value=False,
            help="Ignore cache and fetch fresh data"
        )
    
    with col2:
        clear_cache_btn = st.button(
            "🗑️ Clear Cache",
            use_container_width=True
        )
    
    if clear_cache_btn:
        db.clear_old_cache(days=0)
        st.success("Cache cleared!")
    
    # Data freshness indicator
    st.markdown("---")
    st.markdown("### 📊 Cache Status")
    is_fresh = db.is_data_fresh(batsman, bowler, days=7)
    status_color = "🟢" if is_fresh else "🔴"
    st.info(f"{status_color} Data is {'fresh' if is_fresh else 'stale'}")

# ═══════════════════════════════════════════════════════════════════════════════
# MAIN CONTENT
# ═══════════════════════════════════════════════════════════════════════════════

# Header
st.markdown(f"""
    <div class="header">
        <h1>🏏 Batsman vs Bowler Head-to-Head Analyzer</h1>
        <p>Comprehensive Cricket Analytics Dashboard</p>
    </div>
""", unsafe_allow_html=True)

# Main section title
st.markdown(f"## {batsman} vs {bowler}")
st.markdown(f"*Format: {match_format} | Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")

# ═══════════════════════════════════════════════════════════════════════════════
# DATA LOADING AND PROCESSING
# ═══════════════════════════════════════════════════════════════════════════════

@st.cache_resource
def get_database():
    """Get database connection"""
    return CricketDatabase("players.db")

@st.cache_data(ttl=3600)
def load_h2h_data(batsman_name, bowler_name, fmt, refresh=False):
    """Load H2H data with caching"""
    db = get_database()
    
    # Check cache freshness
    if not refresh and not db.is_data_fresh(batsman_name, bowler_name, days=7):
        st.info("⏳ Cache is stale. Fetching fresh data...")
        refresh = True
    
    # Try to load from database
    if not refresh:
        cached_data = db.get_h2h_data(batsman_name, bowler_name, fmt)
        if cached_data is not None and len(cached_data) > 0:
            st.success("✓ Loaded data from cache")
            return cached_data
    
    # Scrape fresh data
    with st.spinner("🔄 Fetching fresh data..."):
        scraper = CricketScraper()
        match_data = scrape_with_retry(scraper, batsman_name, bowler_name, fmt)
        
        if match_data:
            # Validate and save to database
            validated_data = [d for d in match_data if scraper.validate_data(d)]
            if validated_data:
                db.insert_match_data(validated_data)
                db.update_stats_cache(batsman_name, bowler_name, fmt)
                st.success(f"✓ Fetched and cached {len(validated_data)} records")
                
                # Load and return
                return db.get_h2h_data(batsman_name, bowler_name, fmt)
            else:
                st.warning("⚠ No valid data retrieved")
                return None
        else:
            st.warning("⚠ No data found for this combination")
            return None

# Load data
if force_refresh:
    st.cache_data.clear()

data = load_h2h_data(batsman, bowler, match_format if match_format != "All" else None, 
                     refresh=force_refresh)

# ═══════════════════════════════════════════════════════════════════════════════
# CONTENT RENDERING
# ═══════════════════════════════════════════════════════════════════════════════

if data is not None and len(data) > 0:
    # Initialize analyzer
    analyzer = CricketAnalyzer(data)
    metrics = analyzer.calculate_h2h_metrics()
    dismissal_summary = analyzer.get_dismissal_summary()
    boundary_summary = analyzer.get_boundary_summary()
    phase_analysis = analyzer.get_phase_analysis()
    format_stats = analyzer.get_format_wise_stats()
    
    # ═══════════════════════════════════════════════════════════════════════════
    # KEY STATISTICS CARDS
    # ═══════════════════════════════════════════════════════════════════════════
    
    st.markdown("## 📊 Key Statistics")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric(
            label="Total Runs",
            value=metrics['total_runs'],
            delta=f"{metrics['average_score']:.1f} avg",
        )
    
    with col2:
        st.metric(
            label="Strike Rate",
            value=f"{metrics['strike_rate']:.2f}",
            delta="per 100 balls"
        )
    
    with col3:
        st.metric(
            label="Average",
            value=f"{metrics['average']:.2f}",
            delta=f"{dismissal_summary['dismissals']} dismissals"
        )
    
    with col4:
        st.metric(
            label="Matches",
            value=metrics['matches_played'],
            delta=f"{dismissal_summary['not_out_rate']:.1f}% NO"
        )
    
    with col5:
        st.metric(
            label="Highest Score",
            value=metrics['highest_score'],
            delta=f"{boundary_summary['total_boundaries']} boundaries"
        )
    
    # ═══════════════════════════════════════════════════════════════════════════
    # DETAILED STATISTICS TABS
    # ═══════════════════════════════════════════════════════════════════════════
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📈 Overview",
        "🎯 Dismissals",
        "🚀 Boundaries",
        "📊 Format Analysis",
        "📉 Trends"
    ])
    
    # TAB 1: OVERVIEW
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Batting Summary")
            summary_data = {
                'Metric': ['Runs', 'Balls', 'Strike Rate', 'Average', 'Dot Ball %', 'Boundary %'],
                'Value': [
                    metrics['total_runs'],
                    metrics['balls_faced'],
                    f"{metrics['strike_rate']:.2f}",
                    f"{metrics['average']:.2f}",
                    f"{metrics['dot_ball_percentage']:.2f}%",
                    f"{metrics['boundary_percentage']:.2f}%"
                ]
            }
            st.dataframe(pd.DataFrame(summary_data), use_container_width=True)
        
        with col2:
            st.markdown("### Match Performance")
            fig_runs = px.bar(
                data,
                x=data.index,
                y='runs',
                title="Runs Per Match",
                labels={'runs': 'Runs', 'index': 'Match #'},
                color='runs',
                color_continuous_scale='Viridis'
            )
            st.plotly_chart(fig_runs, use_container_width=True)
        
        # Runs distribution
        col1, col2 = st.columns(2)
        
        with col1:
            fig_dist = px.histogram(
                data,
                x='runs',
                nbins=20,
                title="Distribution of Runs",
                labels={'runs': 'Runs', 'count': 'Frequency'},
                color_discrete_sequence=['#667eea']
            )
            st.plotly_chart(fig_dist, use_container_width=True)
        
        with col2:
            # Pie chart: Scoring vs Dot balls
            scoring_balls = metrics['balls_faced'] - (metrics['balls_faced'] * metrics['dot_ball_percentage'] / 100)
            dot_balls = metrics['balls_faced'] * metrics['dot_ball_percentage'] / 100
            
            fig_pie = px.pie(
                values=[scoring_balls, dot_balls],
                names=['Scoring Balls', 'Dot Balls'],
                title="Dot Balls vs Scoring",
                color_discrete_sequence=['#667eea', '#f0f0f0']
            )
            st.plotly_chart(fig_pie, use_container_width=True)
    
    # TAB 2: DISMISSALS
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Dismissal Record")
            dismissal_data = {
                'Status': ['Dismissed', 'Not Out'],
                'Count': [dismissal_summary['dismissals'], dismissal_summary['not_outs']],
                'Percentage': [f"{dismissal_summary['dismissal_rate']:.1f}%", 
                              f"{dismissal_summary['not_out_rate']:.1f}%"]
            }
            st.dataframe(pd.DataFrame(dismissal_data), use_container_width=True)
            
            # Dismissal gauge
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=dismissal_summary['not_out_rate'],
                title={'text': "Not Out Rate (%)"},
                delta={'reference': 50},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 25], 'color': "lightgray"},
                        {'range': [25, 50], 'color': "gray"},
                        {'range': [50, 75], 'color': "lightgreen"},
                        {'range': [75, 100], 'color': "green"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 50
                    }
                }
            ))
            st.plotly_chart(fig_gauge, use_container_width=True)
        
        with col2:
            st.markdown("### Dismissal Trend")
            data_sorted = data.sort_values('date').copy()
            data_sorted['cumulative_dismissals'] = data_sorted['dismissal'].cumsum()
            
            fig_trend = px.line(
                data_sorted,
                x='date',
                y='cumulative_dismissals',
                title="Cumulative Dismissals Over Time",
                markers=True,
                labels={'date': 'Date', 'cumulative_dismissals': 'Dismissals'}
            )
            st.plotly_chart(fig_trend, use_container_width=True)
    
    # TAB 3: BOUNDARIES
    with tab3:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Boundary Breakdown")
            boundary_data = {
                'Metric': ['Total Fours', 'Total Sixes', 'Runs from 4s', 'Runs from 6s', 'Total Boundary Runs'],
                'Count': [
                    boundary_summary['total_fours'],
                    boundary_summary['total_sixes'],
                    boundary_summary['runs_from_fours'],
                    boundary_summary['runs_from_sixes'],
                    boundary_summary['total_boundary_runs']
                ]
            }
            st.dataframe(pd.DataFrame(boundary_data), use_container_width=True)
            
            # Fours vs Sixes
            fig_fours_sixes = px.bar(
                x=['Fours', 'Sixes'],
                y=[boundary_summary['total_fours'], boundary_summary['total_sixes']],
                title="Fours vs Sixes",
                color=['Fours', 'Sixes'],
                color_discrete_map={'Fours': '#667eea', 'Sixes': '#764ba2'},
                labels={'y': 'Count', 'x': 'Boundary Type'}
            )
            st.plotly_chart(fig_fours_sixes, use_container_width=True)
        
        with col2:
            st.markdown("### Runs Contribution")
            runs_sources = ['Fours', 'Sixes', 'Other Runs']
            runs_values = [
                boundary_summary['runs_from_fours'],
                boundary_summary['runs_from_sixes'],
                metrics['total_runs'] - boundary_summary['total_boundary_runs']
            ]
            
            fig_runs_contrib = px.pie(
                values=runs_values,
                names=runs_sources,
                title="Runs Contribution by Type"
            )
            st.plotly_chart(fig_runs_contrib, use_container_width=True)
    
    # TAB 4: FORMAT ANALYSIS
    with tab4:
        st.markdown("### Performance by Format")
        
        if format_stats:
            cols = st.columns(len(format_stats))
            for idx, (fmt, stats) in enumerate(format_stats.items()):
                with cols[idx]:
                    st.markdown(f"#### {fmt}")
                    col_a, col_b = st.columns(2)
                    with col_a:
                        st.metric("Runs", stats['total_runs'])
                        st.metric("SR", f"{stats['strike_rate']:.2f}")
                    with col_b:
                        st.metric("Avg", f"{stats['average']:.2f}")
                        st.metric("Matches", stats['matches_played'])
        
        # Format comparison chart
        format_names = list(format_stats.keys())
        format_runs = [format_stats[fmt]['total_runs'] for fmt in format_names]
        format_sr = [format_stats[fmt]['strike_rate'] for fmt in format_names]
        
        fig_format = go.Figure()
        fig_format.add_trace(go.Bar(x=format_names, y=format_runs, name='Runs', marker_color='#667eea'))
        fig_format.add_trace(go.Scatter(x=format_names, y=format_sr, name='Strike Rate', 
                                       yaxis='y2', mode='lines+markers', marker_color='#764ba2'))
        fig_format.update_layout(
            title="Format Comparison",
            xaxis_title="Format",
            yaxis_title="Runs",
            yaxis2=dict(title="Strike Rate", overlaying='y', side='right'),
            hovermode='x unified'
        )
        st.plotly_chart(fig_format, use_container_width=True)
    
    # TAB 5: TRENDS
    with tab5:
        st.markdown("### Performance Trends")
        
        performance_trend = analyzer.get_performance_trend()
        
        if len(performance_trend) > 0:
            col1, col2 = st.columns(2)
            
            with col1:
                fig_cumulative = px.area(
                    performance_trend,
                    x='date',
                    y='cumulative_runs',
                    title="Cumulative Runs Over Time",
                    labels={'date': 'Date', 'cumulative_runs': 'Cumulative Runs'}
                )
                st.plotly_chart(fig_cumulative, use_container_width=True)
            
            with col2:
                fig_sr_trend = px.line(
                    performance_trend,
                    x='date',
                    y='cumulative_sr',
                    title="Strike Rate Trend",
                    markers=True,
                    labels={'date': 'Date', 'cumulative_sr': 'Strike Rate'}
                )
                st.plotly_chart(fig_sr_trend, use_container_width=True)
    
    # ═══════════════════════════════════════════════════════════════════════════
    # RAW DATA VIEW
    # ═══════════════════════════════════════════════════════════════════════════
    
    st.markdown("---")
    st.markdown("## 📋 Raw Match Data")
    
    with st.expander("View All Records"):
        st.dataframe(
            data.sort_values('date', ascending=False),
            use_container_width=True,
            height=400
        )
    
    # ═══════════════════════════════════════════════════════════════════════════
    # DETAILED ANALYSIS REPORT
    # ═══════════════════════════════════════════════════════════════════════════
    
    st.markdown("---")
    with st.expander("📄 Detailed Analysis Report"):
        report = analyzer.generate_report()
        st.text(report)
        
        # Download report
        st.download_button(
            label="📥 Download Report",
            data=report,
            file_name=f"h2h_report_{batsman}_vs_{bowler}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain"
        )

else:
    # No data available
    st.warning("⚠️ No data available for the selected combination")
    st.info("""
        💡 **Suggestions:**
        - Try different player combinations
        - Check if player names are spelled correctly
        - Use the 'Force Refresh' option to fetch fresh data
        - Ensure you have an internet connection
    """)

# ═══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════════════════════════

st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #999; padding: 20px;'>
        <p>🏏 Cricket H2H Analyzer v1.0 | Built with Streamlit, Plotly & SQLite</p>
        <p>Data Sources: ESPN Cricinfo, Cricsheet | Last Updated: """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """</p>
    </div>
""", unsafe_allow_html=True)

# Close database connection
db.close()
