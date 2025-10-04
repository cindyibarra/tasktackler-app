import streamlit as st
import datetime
import time
import pandas as pd
from streamlit_option_menu import option_menu
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS to match the HTML design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Segoe+UI:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Sidebar Styles */
    .css-1d391kg {
        background: white;
        box-shadow: 0 0 25px rgba(0,0,0,0.1);
    }
    
    /* Header Styles */
    .header-container {
        background: white;
        padding: 15px 30px;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        margin-bottom: 25px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    
    .page-title {
        font-size: 28px;
        font-weight: 700;
        color: #333;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .user-profile {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 8px 15px;
        background: #f8f9fa;
        border-radius: 25px;
    }
    
    .user-avatar {
        width: 35px;
        height: 35px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-size: 14px;
    }
    
    .user-name {
        font-weight: 600;
        color: #333;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Card Styles */
    .card {
        background: white;
        border-radius: 15px;
        padding: 25px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        margin-bottom: 25px;
    }
    
    .card-title {
        font-size: 20px;
        font-weight: 600;
        color: #333;
        margin-bottom: 20px;
        padding-bottom: 10px;
        border-bottom: 2px solid #f8f9fa;
        display: flex;
        align-items: center;
        gap: 10px;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Streak Card */
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 30px;
    }
    
    .streak-label {
        font-size: 14px;
        opacity: 0.9;
        margin-bottom: 5px;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .streak-count {
        font-size: 32px;
        font-weight: 700;
        margin-bottom: 10px;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .streak-fire {
        font-size: 24px;
    }
    
    /* Deadline Badge */
    .deadline-badge {
        background: #ff6b6b;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Hours Badge */
    .hours-badge {
        background: #667eea;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Timer Styles */
    .timer-container {
        text-align: center;
        padding: 40px 0;
    }
    
    .timer-display {
        font-size: 72px;
        font-weight: 700;
        color: #333;
        margin: 30px 0;
        font-family: 'Courier New', monospace;
    }
    
    .timer-motto {
        font-size: 18px;
        color: #6c757d;
        margin-bottom: 30px;
        font-style: italic;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .timer-controls {
        display: flex;
        gap: 15px;
        justify-content: center;
        margin-top: 20px;
    }
    
    .timer-btn {
        padding: 15px 30px;
        border: none;
        border-radius: 25px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        font-size: 16px;
        min-width: 120px;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .timer-btn.start {
        background: #51cf66;
        color: white;
    }
    
    .timer-btn.pause {
        background: #ffd43b;
        color: white;
    }
    
    .timer-btn.reset {
        background: #ff6b6b;
        color: white;
    }
    
    /* Motivation Zone Styles */
    .daily-quote {
        background: #f8f9fa;
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 30px;
        border-left: 5px solid #667eea;
    }
    
    .quote-text {
        font-size: 20px;
        font-style: italic;
        color: #495057;
        line-height: 1.6;
        margin-bottom: 15px;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .streak-motivation {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 30px;
    }
    
    .streak-motivation-text {
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 10px;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .stat-card {
        background: #f8f9fa;
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .stat-value {
        font-size: 32px;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 10px;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .stat-label {
        font-size: 14px;
        color: #6c757d;
        font-weight: 600;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Calendar Styles */
    .calendar-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 15px;
    }
    
    .calendar-month {
        font-weight: 600;
        color: #333;
        font-size: 18px;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .calendar-nav {
        display: flex;
        gap: 10px;
    }
    
    .calendar-nav button {
        background: #f8f9fa;
        border: none;
        padding: 8px 12px;
        border-radius: 8px;
        cursor: pointer;
        transition: all 0.3s ease;
        font-weight: bold;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .calendar-nav button:hover {
        background: #667eea;
        color: white;
    }
    
    /* Week Grid */
    .week-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 10px;
        margin-top: 15px;
    }
    
    .day-cell {
        background: #f8f9fa;
        padding: 15px 10px;
        border-radius: 10px;
        text-align: center;
        transition: all 0.3s ease;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .day-cell:hover {
        background: #667eea;
        color: white;
    }
    
    .day-label {
        font-size: 12px;
        color: #6c757d;
        margin-bottom: 5px;
    }
    
    .hours {
        font-size: 16px;
        font-weight: 600;
        color: #333;
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Dashboard'
if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'current_date' not in st.session_state:
    st.session_state.current_date = datetime.datetime.now()

# Sample data
deadlines_data = [
    {"subject": "System Fundamentals", "due_date": "Oct 5, 2025", "badge": "Tomorrow"},
    {"subject": "Application Devt.", "due_date": "Oct 6, 2025", "badge": "2 days"},
    {"subject": "Rizal", "due_date": "Oct 4, 2025", "badge": "Today"}
]

study_history_data = [
    {"date": "Sept 29", "subject": "System Fundamentals", "hours": "4h"},
    {"date": "Oct 2", "subject": "Application Devt.", "hours": "7h"},
    {"date": "Oct 1", "subject": "Rizal", "hours": "2h"}
]

weekly_hours = {
    "Mon": "4h", "Tue": "5h", "Wed": "6h", "Thu": "7h",
    "Fri": "8h", "Sat": "9h", "Sun": "10h"
}

schedule_data = [
    {"time": "10:00 AM", "task": "System Fundamentals"},
    {"time": "01:00 PM", "task": "Application Making"},
    {"time": "07:00 PM", "task": "Rizal History"},
    {"time": "09:00 PM", "task": "Review & Planning"}
]

# Sidebar
with st.sidebar:
    # Logo and Title
    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown('<div class="logo" style="width: 40px; height: 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold; font-size: 18px;">TT</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<h1 style="font-size: 24px; font-weight: 700; color: #333; margin: 0;">Task Tackler</h1>', unsafe_allow_html=True)
    
    # Streak Card
    st.markdown("""
    <div class="streak-card">
        <div class="streak-label">Current Streak</div>
        <div class="streak-count">3 Days</div>
        <div class="streak-fire">🔥</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation Menu
    st.markdown('<div style="font-size: 12px; color: #6c757d; text-transform: uppercase; font-weight: 600; margin-bottom: 15px; padding: 0 10px;">MAIN MENU</div>', unsafe_allow_html=True)
    
    selected = option_menu(
        None,
        ["Dashboard", "AI Smart Calendar", "Focus Timer", "Motivation Zone"],
        icons=['📊', '📅', '⏱️', '💪'],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "transparent"},
            "icon": {"color": "#667eea", "font-size": "20px"},
            "nav-link": {
                "font-size": "16px",
                "text-align": "left",
                "margin": "0px",
                "padding": "15px 20px",
                "border-radius": "12px",
                "font-weight": "600",
                "color": "#333",
                "background-color": "transparent",
                "font-family": "'Segoe UI', sans-serif"
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
                "color": "white",
                "box-shadow": "0 5px 15px rgba(102, 126, 234, 0.4)"
            },
        }
    )
    
    st.session_state.current_page = selected

# Main Content
# Header
col1, col2 = st.columns([3, 1])
with col1:
    st.markdown(f'<h1 class="page-title">{st.session_state.current_page}</h1>', unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="user-profile">
        <div class="user-avatar">JS</div>
        <span class="user-name">Jastine Mae Siega</span>
    </div>
    """, unsafe_allow_html=True)

# Page Content
if st.session_state.current_page == "Dashboard":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown('<div class="card"><h2 class="card-title">📅 Upcoming Deadlines</h2>', unsafe_allow_html=True)
        for deadline in deadlines_data:
            col_deadline, col_badge = st.columns([3, 1])
            with col_deadline:
                st.markdown(f'<div style="font-weight: 600; color: #333; margin-bottom: 5px;">{deadline["subject"]}</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="font-size: 14px; color: #6c757d;">Due: {deadline["due_date"]}</div>', unsafe_allow_html=True)
            with col_badge:
                st.markdown(f'<span class="deadline-badge">{deadline["badge"]}</span>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Study History
        st.markdown('<div class="card"><h2 class="card-title">📚 Study History</h2>', unsafe_allow_html=True)
        df_history = pd.DataFrame(study_history_data)
        st.dataframe(df_history, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        # Weekly Study Hours
        st.markdown('<div class="card"><h2 class="card-title">📊 Weekly Study Hours</h2>', unsafe_allow_html=True)
        week_cols = st.columns(7)
        for i, (day, hours) in enumerate(weekly_hours.items()):
            with week_cols[i]:
                st.markdown(f'''
                <div class="day-cell">
                    <div class="day-label">{day}</div>
                    <div class="hours">{hours}</div>
                </div>
                ''', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # AI Smart Calendar (Mini)
        st.markdown('<div class="card"><h2 class="card-title">🤖 AI Smart Calendar</h2>', unsafe_allow_html=True)
        current_date = st.session_state.current_date
        st.markdown(f'<div class="calendar-month">{current_date.strftime("%B %Y")}</div>', unsafe_allow_html=True)
        
        # Simple calendar display
        cal_cols = st.columns(7)
        days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
        for i, day in enumerate(days):
            with cal_cols[i]:
                st.markdown(f'<div style="text-align: center; padding: 10px; background: #f8f9fa; border-radius: 8px; font-weight: 600; color: #6c757d; font-size: 12px;">{day}</div>', unsafe_allow_html=True)
        
        # Show current day highlighted
        today = datetime.datetime.now().day
        st.markdown(f'<div style="text-align: center; padding: 15px; background: #667eea; color: white; border-radius: 8px; font-weight: bold; margin-top: 5px;">{today}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.current_page == "AI Smart Calendar":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # AI Smart Calendar
        st.markdown('<div class="card"><h2 class="card-title">📅 AI Smart Calendar</h2>', unsafe_allow_html=True)
        
        # Calendar navigation
        cal_col1, cal_col2, cal_col3 = st.columns([1, 2, 1])
        with cal_col1:
            if st.button("‹", key="prev_month"):
                st.session_state.current_date = st.session_state.current_date.replace(month=st.session_state.current_date.month-1)
        with cal_col2:
            st.markdown(f'<div class="calendar-month" style="text-align: center;">{st.session_state.current_date.strftime("%B %Y")}</div>', unsafe_allow_html=True)
        with cal_col3:
            if st.button("›", key="next_month"):
                st.session_state.current_date = st.session_state.current_date.replace(month=st.session_state.current_date.month+1)
        
        # Calendar grid
        days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
        cal_grid_cols = st.columns(7)
        for i, day in enumerate(days):
            with cal_grid_cols[i]:
                st.markdown(f'<div style="text-align: center; padding: 10px; background: #f8f9fa; border-radius: 8px; font-weight: 600; color: #6c757d; font-size: 12px;">{day}</div>', unsafe_allow_html=True)
        
        # Show current day
        today = datetime.datetime.now().day
        st.markdown(f'<div style="text-align: center; padding: 15px; background: #667eea; color: white; border-radius: 8px; font-weight: bold; margin-top: 5px;">{today}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        # Today's Schedule
        st.markdown('<div class="card"><h2 class="card-title">📋 Today\'s Schedule</h2>', unsafe_allow_html=True)
        for schedule in schedule_data:
            st.markdown(f'''
            <div style="display: flex; align-items: center; gap: 15px; padding: 12px 0; border-bottom: 1px solid #e9ecef;">
                <div style="font-weight: 600; color: #333; min-width: 80px; font-size: 14px;">{schedule["time"]}</div>
                <div style="color: #495057; font-size: 14px;">{schedule["task"]}</div>
            </div>
            ''', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.current_page == "Focus Timer":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="timer-container">', unsafe_allow_html=True)
    st.markdown('<h2 class="card-title">⏱️ Focus Timer</h2>', unsafe_allow_html=True)
    st.markdown('<div class="timer-motto">Focus now, succeed later!</div>', unsafe_allow_html=True)
    
    # Timer display
    minutes = st.session_state.timer_time // 60
    seconds = st.session_state.timer_time % 60
    timer_display = f"{minutes:02d}:{seconds:02d}"
    st.markdown(f'<div class="timer-display">{timer_display}</div>', unsafe_allow_html=True)
    
    # Timer controls
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Start", key="start_timer", type="primary"):
            st.session_state.timer_running = True
    with col2:
        if st.button("Pause", key="pause_timer"):
            st.session_state.timer_running = False
    with col3:
        if st.button("Reset", key="reset_timer"):
            st.session_state.timer_running = False
            st.session_state.timer_time = 25 * 60
    
    # Timer logic
    if st.session_state.timer_running and st.session_state.timer_time > 0:
        time.sleep(1)
        st.session_state.timer_time -= 1
        st.rerun()
    elif st.session_state.timer_time == 0 and st.session_state.timer_running:
        st.session_state.timer_running = False
        st.success("Focus session completed! 🎉")
        st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.current_page == "Motivation Zone":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div style="text-align: center;">', unsafe_allow_html=True)
    st.markdown('<h2 class="card-title">💪 Motivation Zone</h2>', unsafe_allow_html=True)
    
    # Daily Quote
    st.markdown('''
    <div class="daily-quote">
        <div class="quote-text">
            "Believe in yourself! You are capable of amazing things when you put your mind to it. Every small step forward is progress worth celebrating."
        </div>
        <div style="font-weight: 600; color: #667eea;">Daily Quote of the Day</div>
    </div>
    ''', unsafe_allow_html=True)
    
    # Streak Motivation
    st.markdown('''
    <div class="streak-motivation">
        <div class="streak-motivation-text">Day 3 Streak - Keep going! 🔥</div>
        <div>You're building amazing habits!</div>
    </div>
    ''', unsafe_allow_html=True)
    
    # Statistics Grid
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('''
        <div class="stat-card">
            <div class="stat-value">2</div>
            <div class="stat-label">Tasks Completed</div>
        </div>
        ''', unsafe_allow_html=True)
        st.markdown('''
        <div class="stat-card">
            <div class="stat-value">87%</div>
            <div class="stat-label">Focus Rate</div>
        </div>
        ''', unsafe_allow_html=True)
    with col2:
        st.markdown('''
        <div class="stat-card">
            <div class="stat-value">9</div>
            <div class="stat-label">Total Study Time</div>
        </div>
        ''', unsafe_allow_html=True)
        st.markdown('''
        <div class="stat-card">
            <div class="stat-value">12</div>
            <div class="stat-label">Goals Achieved</div>
        </div>
        ''', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
