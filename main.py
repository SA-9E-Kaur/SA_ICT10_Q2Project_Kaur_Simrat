from pyscript import display, document

club_info = {
    "chess": {
        "name": "Chess Club",
        "description": "A club for students who enjoy strategic thinking and chess matches.",
        "meeting_time": "Wednesday 3:30–5:00 PM",
        "location": "Room 405",
        "advisor": "Mr. Santos",
        "members": 20,
        "category": "Academic"
    },
    "drama": {
        "name": "Drama Club",
        "description": "A creative space for acting, theater, and stage performances.",
        "meeting_time": "Monday & Thursday 4:00–6:00 PM",
        "location": "MM Hall",
        "advisor": "Ms. Evangelista",
        "members": 22,
        "category": "Arts"
    },
    "robotics": {
        "name": "Robotics Club",
        "description": "Design, build, and program robots for school competitions.",
        "meeting_time": "Tuesday 3:45–5:30 PM",
        "location": "Computer Lab",
        "advisor": "Ms. Pasco",
        "members": 18,
        "category": "Academic"
    },
    "debate": {
        "name": "Debate Club",
        "description": "Enhances public speaking and critical thinking skills.",
        "meeting_time": "Friday 3:30–5:00 PM",
        "location": "Room 507",
        "advisor": "Ms. Carabot",
        "members": 12,
        "category": "Academic"
    },
    "art": {
        "name": "Art Club",
        "description": "Explores creativity through various art forms and techniques.",
        "meeting_time": "Wednesday 3:45–5:15 PM",
        "location": "Art Room",
        "advisor": "Mr. Balajadia",
        "members": 20,
        "category": "Arts"
    }
}

def show_club_info(e):
    document.getElementById("club-info").innerHTML = ""

    key = document.getElementById("club-select").value
    if key in club_info:
        info = club_info[key]
        display(
f"""
Name: {info['name']}
Description: {info['description']}
Meeting Time: {info['meeting_time']}
Location: {info['location']}
Advisor: {info['advisor']}
Members: {info['members']}
Category: {info['category']}
""",
            target="club-info"
        )

