from flask import Flask, render_template, request, session, redirect
import mysql.connector

app = Flask(__name__)
app.secret_key = "projectallocation123"

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_sql_password",
    database="project_allocation"
)

cursor = db.cursor()



@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():

    student_id = request.form['student_id']
    password = request.form['password']

    query = """
    SELECT * FROM students
    WHERE student_id=%s
    AND password=%s
    """

    cursor.execute(query, (student_id, password))

    student = cursor.fetchone()

    if student:

        session['student_id'] = student[0]
        session['student_name'] = student[1]

        return redirect('/dashboard')

    return render_template(
        'login.html',
        error="Invalid Student ID or Password"
    )



@app.route('/projects')
def projects():

    search = request.args.get('search', '')

    if search:

        cursor.execute(
            """
            SELECT * FROM projects
            WHERE title LIKE %s
            OR domain LIKE %s
            """,
            ("%" + search + "%",
             "%" + search + "%")
        )

    else:

        cursor.execute(
            "SELECT * FROM projects"
        )

    projects = cursor.fetchall()

    student_id = session['student_id']

    cursor.execute(
        """
        SELECT project_id
        FROM allocations
        WHERE student_id=%s
        """,
        (student_id,)
    )

    selected_project = cursor.fetchone()

    return render_template(
        'projects.html',
        projects=projects,
        selected_project=selected_project,
        search=search
    )


@app.route('/select_project/<project_id>')
def select_project(project_id):

    cursor.execute(
        "SELECT * FROM projects WHERE project_id=%s",
        (project_id,)
    )

    project = cursor.fetchone()

    return render_template(
        'confirm_project.html',
        project=project,
        student_id=session['student_id'],
        student_name=session['student_name']
    )



@app.route('/confirm_selection/<project_id>', methods=['POST'])
def confirm_selection(project_id):

    student_id = session['student_id']

    # Check if student already selected a project
    cursor.execute(
        """
        SELECT * FROM allocations
        WHERE student_id=%s
        """,
        (student_id,)
    )

    existing = cursor.fetchone()

    if existing:

        return redirect('/projects')

    # Save allocation
    cursor.execute(
        """
        INSERT INTO allocations
        (student_id, project_id)
        VALUES (%s, %s)
        """,
        (student_id, project_id)
    )

    # Lock selected project
    cursor.execute(
        """
        UPDATE projects
        SET status='Locked'
        WHERE project_id=%s
        """,
        (project_id,)
    )

    db.commit()

    return redirect('/projects')




@app.route('/dashboard')
def dashboard():

    student_id = session['student_id']

    cursor.execute("""
        SELECT projects.project_id,
               projects.title,
               projects.domain
        FROM allocations
        JOIN projects
        ON allocations.project_id = projects.project_id
        WHERE allocations.student_id=%s
    """, (student_id,))

    project = cursor.fetchone()

    return render_template(
        'dashboard.html',
        student_name=session['student_name'],
        project=project
    )




@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)