from flask import Flask, render_template, jsonify
import sqlite3
from datetime import datetime, timedelta
import random

app = Flask(__name__)

# Mock data generator
def init_db():
    """Initialize mock database with team member data"""
    conn = sqlite3.connect('team_data.db')
    c = conn.cursor()
    
    # Create tables
    c.execute('''CREATE TABLE IF NOT EXISTS team_members
                 (id INTEGER PRIMARY KEY, name TEXT, role TEXT, expertise TEXT, 
                  performance_score REAL, culture_alignment REAL)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS skills
                 (id INTEGER PRIMARY KEY, member_id INTEGER, skill_name TEXT, 
                  proficiency REAL, FOREIGN KEY(member_id) REFERENCES team_members(id))''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS collaborations
                 (id INTEGER PRIMARY KEY, member1_id INTEGER, member2_id INTEGER, 
                  interaction_count INTEGER, last_interaction TEXT)''')
    
    # Mock team members
    members = [
        (1, 'Alice Chen', 'Senior Engineer', 'Backend Development', 4.5, 0.92),
        (2, 'Bob Smith', 'Frontend Developer', 'UI/UX Design', 4.2, 0.85),
        (3, 'Carol Martinez', 'Data Scientist', 'ML/AI', 4.7, 0.88),
        (4, 'David Kim', 'DevOps Engineer', 'Infrastructure', 4.0, 0.79),
        (5, 'Emma Johnson', 'Product Designer', 'User Research', 4.3, 0.91),
        (6, 'Frank Lee', 'Junior Developer', 'Full Stack', 3.5, 0.82)
    ]
    
    c.execute('DELETE FROM team_members')
    c.executemany('INSERT INTO team_members VALUES (?,?,?,?,?,?)', members)
    
    # Mock skills
    skills = [
        (1, 1, 'Python', 0.95), (2, 1, 'Django', 0.90), (3, 1, 'PostgreSQL', 0.85),
        (4, 2, 'React', 0.90), (5, 2, 'TypeScript', 0.85), (6, 2, 'CSS', 0.88),
        (7, 3, 'TensorFlow', 0.92), (8, 3, 'Python', 0.95), (9, 3, 'Statistics', 0.90),
        (10, 4, 'Docker', 0.88), (11, 4, 'Kubernetes', 0.82), (12, 4, 'AWS', 0.85),
        (13, 5, 'Figma', 0.93), (14, 5, 'User Testing', 0.87), (15, 5, 'Prototyping', 0.90),
        (16, 6, 'JavaScript', 0.75), (17, 6, 'Node.js', 0.70), (18, 6, 'React', 0.72)
    ]
    
    c.execute('DELETE FROM skills')
    c.executemany('INSERT INTO skills VALUES (?,?,?,?)', skills)
    
    # Mock collaborations
    collab = [
        (1, 1, 2, 45, '2025-10-13'), (2, 1, 3, 32, '2025-10-12'),
        (3, 2, 5, 58, '2025-10-14'), (4, 3, 4, 21, '2025-10-10'),
        (5, 1, 6, 67, '2025-10-13'), (6, 2, 6, 43, '2025-10-11')
    ]
    
    c.execute('DELETE FROM collaborations')
    c.executemany('INSERT INTO collaborations VALUES (?,?,?,?,?)', collab)
    
    conn.commit()
    conn.close()

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/team-overview')
def team_overview():
    """Get team overview data"""
    conn = sqlite3.connect('team_data.db')
    c = conn.cursor()
    
    c.execute('SELECT name, role, performance_score, culture_alignment FROM team_members')
    members = c.fetchall()
    
    data = {
        'members': [
            {
                'name': m[0],
                'role': m[1],
                'performance': m[2],
                'alignment': m[3]
            } for m in members
        ],
        'avg_performance': sum(m[2] for m in members) / len(members),
        'avg_alignment': sum(m[3] for m in members) / len(members)
    }
    
    conn.close()
    return jsonify(data)

@app.route('/api/skills-heatmap')
def skills_heatmap():
    """Get skills distribution data"""
    conn = sqlite3.connect('team_data.db')
    c = conn.cursor()
    
    c.execute('''SELECT tm.name, s.skill_name, s.proficiency 
                 FROM team_members tm 
                 JOIN skills s ON tm.id = s.member_id''')
    
    skills = c.fetchall()
    
    data = {
        'labels': list(set(s[1] for s in skills)),
        'datasets': {}
    }
    
    for skill in skills:
        name, skill_name, prof = skill
        if name not in data['datasets']:
            data['datasets'][name] = {}
        data['datasets'][name][skill_name] = prof
    
    conn.close()
    return jsonify(data)

@app.route('/api/collaboration-network')
def collaboration_network():
    """Get collaboration patterns"""
    conn = sqlite3.connect('team_data.db')
    c = conn.cursor()
    
    c.execute('''SELECT tm1.name, tm2.name, c.interaction_count 
                 FROM collaborations c
                 JOIN team_members tm1 ON c.member1_id = tm1.id
                 JOIN team_members tm2 ON c.member2_id = tm2.id''')
    
    collabs = c.fetchall()
    
    data = [
        {'source': c[0], 'target': c[1], 'value': c[2]}
        for c in collabs
    ]
    
    conn.close()
    return jsonify(data)

@app.route('/api/alignment-metrics')
def alignment_metrics():
    """Get culture alignment trends"""
    # Mock trend data
    dates = [(datetime.now() - timedelta(days=x)).strftime('%Y-%m-%d') for x in range(30, 0, -1)]
    
    data = {
        'dates': dates,
        'alignment_scores': [round(0.75 + random.random() * 0.2, 2) for _ in dates]
    }
    
    return jsonify(data)

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5001)
