# Job Application Tracker

A web-based application built using Python Flask and SQLite to help job seekers organize, monitor, and manage their job applications in one place.

## Features

- **Dashboard:** View total applications, interviews, selections, and rejections.
- **Add Applications:** Save company name, job role, location, salary, dates, job link, and notes.
- **View Applications:** Display all saved job applications.
- **Edit Applications:** Update existing application details.
- **Delete Applications:** Remove unwanted application records with confirmation.
- **Search:** Find applications by company name or job role.
- **Filter:** Filter applications by status.
- **Notifications:** Receive success messages after adding, editing, or deleting records.
- **Responsive UI:** Bootstrap-based interface.

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Bootstrap 5
- Jinja2

## Project Structure

```text
Job_Application_Tracker/
│
├── instance/
├── templates/
│   ├── base.html
│   ├── index.html
│   └── form.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

The SQLite database is created automatically when the application starts.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Job_Application_Tracker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows CMD)

```cmd
venv\Scripts\activate.bat
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

## Database

The project uses SQLite to store job application information locally. The database file is generated automatically inside the `instance` folder.

## Future Improvements

- User registration and login.
- Application deadline reminders.
- Data export to Excel or CSV.
- Advanced dashboard charts.
- Deployment to a cloud hosting platform.

## Author

Developed as a Python Flask portfolio project.