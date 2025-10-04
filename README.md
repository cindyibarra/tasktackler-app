# Task Tackler - Streamlit Version

A modern, interactive task management and productivity application built with Streamlit that replicates the exact design and functionality of the original HTML version.

## Features

- **Dashboard**: Overview of upcoming deadlines, study history, and weekly study hours
- **AI Smart Calendar**: Interactive calendar with navigation and today's schedule
- **Focus Timer**: Pomodoro-style timer with start, pause, and reset functionality
- **Motivation Zone**: Daily quotes, streak tracking, and achievement statistics

## Installation

1. **Clone or download the project files**
   ```bash
   # Make sure you have the following files:
   # - app.py
   # - requirements.txt
   # - README.md
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't open automatically, copy the URL from the terminal

## Usage

### Navigation
- Use the sidebar menu to switch between different sections
- The current page is highlighted in purple
- All navigation maintains the same visual design as the original HTML

### Dashboard
- View upcoming deadlines with urgency badges
- Check study history in a clean table format
- Monitor weekly study hours in an interactive grid
- Quick calendar preview

### AI Smart Calendar
- Navigate between months using arrow buttons
- View today's schedule in the right panel
- Current day is highlighted in blue

### Focus Timer
- Click "Start" to begin a 25-minute focus session
- Use "Pause" to temporarily stop the timer
- Click "Reset" to return to 25:00
- Timer automatically alerts when session is complete

### Motivation Zone
- Read daily motivational quotes
- Track your current streak
- View achievement statistics in an organized grid

## Customization

The application uses the same color scheme and styling as the original HTML:
- **Primary Colors**: Purple gradient (#667eea to #764ba2)
- **Accent Colors**: Red-orange for streaks (#ff6b6b to #ee5a24)
- **Typography**: Segoe UI font family
- **Layout**: Card-based design with rounded corners and shadows

## Technical Details

- **Framework**: Streamlit
- **Styling**: Custom CSS matching the original design
- **State Management**: Streamlit session state
- **Data**: Sample data included (can be replaced with real data sources)

## File Structure

```
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Requirements

- Python 3.7+
- Streamlit 1.28.0+
- pandas 1.5.0+
- plotly 5.15.0+
- streamlit-option-menu 0.3.6+

## Notes

- The application maintains the exact same visual appearance as the original HTML version
- All interactive features are preserved
- The timer functionality works in real-time
- Navigation between pages is seamless
- Responsive design works on different screen sizes

## Troubleshooting

If you encounter any issues:

1. **Dependencies not installing**: Make sure you have pip updated
   ```bash
   pip install --upgrade pip
   ```

2. **Port already in use**: Streamlit will automatically find an available port

3. **Styling issues**: Make sure all CSS is properly loaded by refreshing the page

4. **Timer not working**: This is normal behavior in Streamlit - the timer updates on each interaction

For any other issues, check the Streamlit documentation or create an issue in the project repository.
