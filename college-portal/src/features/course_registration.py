def register_course(course_name, student_id):
    # Logic to register a student for a course
    print(f"Student {student_id} registered for course: {course_name}")

def drop_course(course_name, student_id):
    # Logic to drop a course for a student
    print(f"Student {student_id} dropped the course: {course_name}")

def list_courses():
    # Logic to list available courses
    available_courses = ["Math 101", "Physics 201", "Chemistry 301"]
    return available_courses

def check_registration_status(student_id):
    # Logic to check if a student is registered for any courses
    print(f"Checking registration status for student: {student_id}")