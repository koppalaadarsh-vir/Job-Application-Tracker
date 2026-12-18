
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "development-only-secret-key"
)

# DATABASE LOCATION
os.makedirs(app.instance_path, exist_ok=True)

DATABASE = os.path.join(app.instance_path, "job_tracker.db")


# CONNECT TO DATABASE
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# CREATE DATABASE TABLE
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS job_application (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            location TEXT,
            salary TEXT,
            applied_date TEXT,
            interview_date TEXT,
            status TEXT DEFAULT 'Applied',
            job_link TEXT,
            notes TEXT
        )
    """)

    conn.commit()
    conn.close()


create_table()




# HOME PAGE WITH DASHBOARD, SEARCH AND FILTER
@app.route("/")
def index():

    search = request.args.get("search", "").strip()
    status = request.args.get("status", "").strip()

    conn = get_db_connection()

    # DASHBOARD STATISTICS
    stats = conn.execute("""
        SELECT
            COUNT(*) AS total,
            SUM(CASE WHEN status = 'Interview' THEN 1 ELSE 0 END) AS interviews,
            SUM(CASE WHEN status = 'Selected' THEN 1 ELSE 0 END) AS selected,
            SUM(CASE WHEN status = 'Rejected' THEN 1 ELSE 0 END) AS rejected
        FROM job_application
    """).fetchone()

    # SEARCH AND FILTER
    query = "SELECT * FROM job_application WHERE 1=1"
    parameters = []

    if search:
        query += " AND (company LIKE ? OR role LIKE ?)"
        search_value = "%" + search + "%"
        parameters.extend([search_value, search_value])

    if status:
        query += " AND status = ?"
        parameters.append(status)

    query += " ORDER BY id DESC"

    applications = conn.execute(
        query, parameters
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        applications=applications,
        search=search,
        selected_status=status,
        stats=stats
    )




# ADD APPLICATION
@app.route("/add", methods=["GET", "POST"])
def add_application():

    if request.method == "POST":

        company = request.form.get("company", "").strip()
        role = request.form.get("role", "").strip()

        if not company or not role:
            return "Company and Role are required.", 400

        location = request.form.get("location", "").strip()
        salary = request.form.get("salary", "").strip()
        applied_date = request.form.get("applied_date") or None
        interview_date = request.form.get("interview_date") or None
        status = request.form.get("status", "Applied")
        job_link = request.form.get("job_link", "").strip()
        notes = request.form.get("notes", "").strip()

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO job_application
            (company, role, location, salary, applied_date,
             interview_date, status, job_link, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            company, role, location, salary, applied_date,
            interview_date, status, job_link, notes
        ))

        conn.commit()
        conn.close()

        flash("Application added successfully!", "success")

        return redirect(url_for("index"))

    return render_template("form.html")

# EDIT EXISTING APPLICATION
@app.route("/edit/<int:job_id>", methods=["GET", "POST"])
def edit_application(job_id):

    conn = get_db_connection()

    # Find the application using its ID
    job = conn.execute(
        "SELECT * FROM job_application WHERE id = ?",
        (job_id,)
    ).fetchone()

    if job is None:
        conn.close()
        return "Application not found.", 404

    # Update application when form is submitted
    if request.method == "POST":

        company = request.form.get("company", "").strip()
        role = request.form.get("role", "").strip()

        if not company or not role:
            conn.close()
            return "Company and Role are required.", 400

        location = request.form.get("location", "").strip()
        salary = request.form.get("salary", "").strip()
        applied_date = request.form.get("applied_date") or None
        interview_date = request.form.get("interview_date") or None
        status = request.form.get("status", "Applied")
        job_link = request.form.get("job_link", "").strip()
        notes = request.form.get("notes", "").strip()

        conn.execute("""
            UPDATE job_application
            SET company = ?,
                role = ?,
                location = ?,
                salary = ?,
                applied_date = ?,
                interview_date = ?,
                status = ?,
                job_link = ?,
                notes = ?
            WHERE id = ?
        """, (
            company, role, location, salary,
            applied_date, interview_date, status,
            job_link, notes, job_id
        ))

        conn.commit()
        conn.close()

        flash("Application updated successfully!", "success")

        return redirect(url_for("index"))

    conn.close()

    return render_template("form.html", job=job)



# DELETE EXISTING APPLICATION
@app.route("/delete/<int:job_id>", methods=["POST"])
def delete_application(job_id):

    conn = get_db_connection()

    # Check whether application exists
    job = conn.execute(
        "SELECT * FROM job_application WHERE id = ?",
        (job_id,)
    ).fetchone()

    if job is None:
        conn.close()
        return "Application not found.", 404

    # Delete application
    conn.execute(
        "DELETE FROM job_application WHERE id = ?",
        (job_id,)
    )

    conn.commit()
    conn.close()

    flash("Application deleted successfully!", "success")

    return redirect(url_for("index"))




if __name__ == "__main__":
    app.run(debug=True)
