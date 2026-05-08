# Job Portal Management System

A Flask-based web application that helps connect job seekers and recruiters through an online job portal platform. Users can create accounts, upload resumes, explore job-related courses, and manage profile information.

## Features

- User Registration and Login
- Resume Upload and Management
- Skill and Course Information
- User Dashboard
- Static and Dynamic Web Pages
- Flask Backend Integration
- MySQL Database Connectivity

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Bootstrap
- MySQL

## Project Structure

```bash
job-portal-main/
│
├── static/
├── templates/
├── venv/
├── main.py
└── README.md
```

## Installation Steps

1. Clone the repository

```bash
git clone https://github.com/Dpmegha/job-portal-main.git
```

2. Navigate to project folder

```bash
cd job-portal-main
```

3. Create virtual environment

```bash
python -m venv venv
```

4. Activate virtual environment

### Windows

```bash
venv\Scripts\activate
```

5. Install dependencies

```bash
pip install -r requirements.txt
```

6. Configure MySQL database

Create a database in MySQL:

```sql
CREATE DATABASE job_portal;
```

Update database configuration in `main.py`.

7. Run the application

```bash
python main.py
```

8. Open browser

```text
http://127.0.0.1:5000
```

## Future Enhancements

- Admin Dashboard
- Job Application System
- Email Notifications
- Resume Filtering
- Company Profiles

## Author

Meghana D P
```
