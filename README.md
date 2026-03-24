# DevTrack

DevTrack is a minimal Django backend API for tracking engineering issues. It allows engineers to report bugs, assign priorities, and track statuses. This project emphasizes pure Python Object-Oriented Programming (OOP) concepts, utilizing JSON files for data storage rather than a traditional relational database.

## How to Run the Project

### Prerequisites
Make sure you have Python (3.8+) installed on your machine. 

### Setup Instructions
1. **Clone the repository:**
   ```bash
   git clone <your-github-repo-url>
   cd devtrack
Create and activate a virtual environment:

Bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
Install dependencies:

Bash
pip install django
Initialize JSON storage files:
Ensure issues.json and reporters.json exist in the root directory and contain empty JSON arrays [].

Run the development server:

Bash
python manage.py runserver
The API will be available at http://localhost:8000/.

API Endpoints
Reporters (/api/reporters/)
POST /api/reporters/: Create a new reporter. Requires a JSON body with id, name, email, and team.

GET /api/reporters/: Retrieve a list of all reporters.

GET /api/reporters/?id=<id>: Retrieve a single reporter by their specific ID.

Issues (/api/issues/)
POST /api/issues/: Create a new issue. Requires a JSON body with id, title, description, status, priority, and reporter_id.

GET /api/issues/: Retrieve a list of all issues.

GET /api/issues/?id=<id>: Retrieve a single issue by its specific ID.

GET /api/issues/?status=<status>: Retrieve a list of issues filtered by their current status (e.g., open, in_progress).