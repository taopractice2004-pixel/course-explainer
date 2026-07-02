from flask import render_template, request
from models import courses, videos
import re

def index():
    query = request.args.get('q', '').strip()
    indexed_courses = list(enumerate(courses, start=1))

    if query:
        q_lower = query.lower()
        indexed_courses = [
            (course_id, c) for course_id, c in indexed_courses
            if q_lower in c.title.lower()
            or q_lower in c.instructor.lower()
            or any(q_lower in topic.lower() for topic in c.topics)
        ]

    return render_template('index.html', courses=indexed_courses, query=query)

def videos_view():
    return render_template('videos.html', videos=videos)

def course(course_id):
    # Convert course_id to integer and get the course from the list
    course_index = int(course_id) - 1
    if 0 <= course_index < len(courses):
        selected_course = courses[course_index]
        return render_template('course.html', course=selected_course)
    else:
        return "Course not found", 404

def contact():
    """Handle contact form display and submission"""
    if request.method == 'POST':
        # Get form data
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        address = request.form.get('address', '').strip()

        # Server-side validation
        errors = {}

        if not name:
            errors['name'] = 'Please enter your name'

        if not email:
            errors['email'] = 'Please enter a valid email address'
        elif not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            errors['email'] = 'Please enter a valid email address'

        if not address:
            errors['address'] = 'Please enter your address (minimum 10 characters)'
        elif len(address) < 10:
            errors['address'] = 'Please enter your address (minimum 10 characters)'

        if errors:
            # Return form with errors
            return render_template('contact.html', errors=errors, name=name, email=email, address=address)

        # Process successful submission
        print(f"Contact form submission: Name: {name}, Email: {email}, Address: {address}")

        # Return success
        return render_template('contact.html', success=True)

    # GET request - render empty form
    return render_template('contact.html')