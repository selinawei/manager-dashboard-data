# Prototype 1: Data-Driven Dashboard

## Design Dimension
**Tech Stack**: Python Flask + Chart.js + SQLite
**Architecture**: Traditional multi-page, server-rendered application

## Features
- Real-time data visualization with Chart.js
- SQLite database for team member data
- Multiple chart types: bar, line, radar
- Performance metrics and culture alignment tracking

## Setup
```bash
pip install -r requirements.txt
python app.py
```

Visit: http://localhost:5001

## Test Plan
1. Verify all charts load correctly
2. Check team member data displays in table
3. Test metric calculations (averages)
4. Verify responsive layout on different screen sizes
5. Test API endpoints return correct JSON data
