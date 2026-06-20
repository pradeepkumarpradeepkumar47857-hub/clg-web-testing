from flask import Flask, render_template

app = Flask(__name__)

# Sample Data
NOTICES = [
    {
        "id": 1,
        "title": "Semester Examination Schedule",
        "date": "2026-06-25",
        "description": "The final semester examinations for all departments will commence from July 15th, 2026. Please check the detailed schedule on the notice board.",
        "important": True
    },
    {
        "id": 2,
        "title": "Annual Cultural Fest - 'AURA 2026'",
        "date": "2026-06-20",
        "description": "Get ready for the biggest event of the year! AURA 2026 is scheduled for August 5th-7th. Registrations for various competitions are now open.",
        "important": False
    },
    {
        "id": 3,
        "title": "Workshop on Artificial Intelligence",
        "date": "2026-06-18",
        "description": "The Computer Science department is organizing a workshop on 'Introduction to AI and ML' on July 2nd. Limited seats available.",
        "important": True
    },
    {
        "id": 4,
        "title": "Placement Drive: Tech Giant Corp",
        "date": "2026-06-15",
        "description": "Tech Giant Corp is visiting our campus for a placement drive on July 10th. Eligible students must register by the end of this week.",
        "important": True
    },
    {
        "id": 5,
        "title": "Holiday Announcement",
        "date": "2026-06-10",
        "description": "The college will remain closed on June 29th on account of the regional festival.",
        "important": False
    }
]

EVENTS = [
    {
        "title": "International Tech Symposium",
        "type": "Seminar",
        "date": "July 5, 2026",
        "description": "A symposium featuring guest speakers from world-renowned technology companies."
    },
    {
        "title": "Robotics Workshop",
        "type": "Workshop",
        "date": "July 12, 2026",
        "description": "Hands-on workshop on building and programming autonomous robots."
    },
    {
        "title": "Inter-College Sports Meet",
        "type": "Sports",
        "date": "August 10-12, 2026",
        "description": "Annual sports event with participation from over 20 colleges in the region."
    },
    {
        "title": "Drama & Music Night",
        "type": "Cultural",
        "date": "August 6, 2026",
        "description": "A night of stellar performances by the college drama and music clubs."
    }
]

DEPARTMENTS = [
    {
        "name": "Computer Science",
        "icon": "fas fa-laptop-code",
        "description": "Focusing on software development, algorithms, and artificial intelligence."
    },
    {
        "name": "Information Technology",
        "icon": "fas fa-network-wired",
        "description": "Practical applications of computing and information systems in business."
    },
    {
        "name": "Mechanical Engineering",
        "icon": "fas fa-cogs",
        "description": "Dealing with the design, construction, and use of machines."
    },
    {
        "name": "Civil Engineering",
        "icon": "fas fa-building",
        "description": "Focusing on the design, construction, and maintenance of physical structures."
    },
    {
        "name": "Electronics & Communication",
        "icon": "fas fa-microchip",
        "description": "Covering electronic devices, circuits, and communication systems."
    }
]

@app.route('/')
def home():
    return render_template('index.html', latest_notices=NOTICES[:3])

@app.route('/about')
def about():
    return render_template('about.html', departments=DEPARTMENTS)

@app.route('/notices')
def notices():
    return render_template('notices.html', notices=NOTICES)

@app.route('/events')
def events():
    return render_template('events.html', events=EVENTS)

@app.route('/departments')
def departments():
    return render_template('departments.html', departments=DEPARTMENTS)

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
