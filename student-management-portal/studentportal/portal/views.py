"""
Views for the Student Management Portal.

Per the assignment brief, database usage is optional — all data below
is hardcoded in Python so the group can focus on templates. Swapping
these lists for `Model.objects.all()` later is a drop-in change; the
templates would not need to change at all, which is itself worth
pointing out during peer teaching (templates don't care where the
context data came from).
"""
from datetime import date
from django.shortcuts import render

# ---------------------------------------------------------------------
# Hardcoded sample data
# ---------------------------------------------------------------------

DEPARTMENTS = [
    {'id': 1, 'name': 'Computer Science', 'head': 'Dr. Amina Hassan', 'students': 142, 'lecturers': 9, 'established': 2003},
    {'id': 2, 'name': 'Business Administration', 'head': 'Dr. John Mwangi', 'students': 210, 'lecturers': 12, 'established': 1998},
    {'id': 3, 'name': 'Electrical Engineering', 'head': 'Dr. Grace Lema', 'students': 98, 'lecturers': 7, 'established': 2007},
    {'id': 4, 'name': 'Health Sciences', 'head': 'Dr. Peter Okoth', 'students': 176, 'lecturers': 11, 'established': 2011},
]

LECTURERS = [
    {'id': 1, 'name': 'Dr. Amina Hassan', 'department': 'Computer Science', 'email': 'a.hassan@university.ac.tz', 'courses': 3, 'office': 'CS-204'},
    {'id': 2, 'name': 'Mr. Elias Komba', 'department': 'Computer Science', 'email': 'e.komba@university.ac.tz', 'courses': 2, 'office': 'CS-118'},
    {'id': 3, 'name': 'Dr. John Mwangi', 'department': 'Business Administration', 'email': 'j.mwangi@university.ac.tz', 'courses': 4, 'office': 'BA-301'},
    {'id': 4, 'name': 'Mrs. Fatuma Ali', 'department': 'Business Administration', 'email': 'f.ali@university.ac.tz', 'courses': 2, 'office': 'BA-215'},
    {'id': 5, 'name': 'Dr. Grace Lema', 'department': 'Electrical Engineering', 'email': 'g.lema@university.ac.tz', 'courses': 3, 'office': 'EE-102'},
    {'id': 6, 'name': 'Dr. Peter Okoth', 'department': 'Health Sciences', 'email': 'p.okoth@university.ac.tz', 'courses': 2, 'office': 'HS-410'},
]

COURSES = [
    {'id': 1, 'code': 'CS201', 'name': 'Data Structures & Algorithms', 'department': 'Computer Science', 'lecturer': 'Dr. Amina Hassan', 'capacity': 60, 'enrolled': 57, 'status': 'Open'},
    {'id': 2, 'code': 'CS310', 'name': 'Database Systems', 'department': 'Computer Science', 'lecturer': 'Mr. Elias Komba', 'capacity': 50, 'enrolled': 50, 'status': 'Full'},
    {'id': 3, 'code': 'BA150', 'name': 'Principles of Marketing', 'department': 'Business Administration', 'lecturer': 'Dr. John Mwangi', 'capacity': 80, 'enrolled': 64, 'status': 'Open'},
    {'id': 4, 'code': 'BA220', 'name': 'Financial Accounting', 'department': 'Business Administration', 'lecturer': 'Mrs. Fatuma Ali', 'capacity': 70, 'enrolled': 41, 'status': 'Open'},
    {'id': 5, 'code': 'EE205', 'name': 'Circuit Analysis', 'department': 'Electrical Engineering', 'lecturer': 'Dr. Grace Lema', 'capacity': 45, 'enrolled': 45, 'status': 'Full'},
    {'id': 6, 'code': 'HS110', 'name': 'Human Anatomy', 'department': 'Health Sciences', 'lecturer': 'Dr. Peter Okoth', 'capacity': 90, 'enrolled': 76, 'status': 'Open'},
]

STUDENTS = [
    {'id': 1001, 'name': 'Neema Shirima', 'department': 'Computer Science', 'year': 2, 'gpa': 3.8, 'status': 'Active', 'email': 'n.shirima@student.ac.tz', 'joined': date(2024, 9, 2)},
    {'id': 1002, 'name': 'David Mushi', 'department': 'Business Administration', 'year': 3, 'gpa': 3.2, 'status': 'Active', 'email': 'd.mushi@student.ac.tz', 'joined': date(2023, 9, 4)},
    {'id': 1003, 'name': 'Halima Juma', 'department': 'Health Sciences', 'year': 1, 'gpa': 3.6, 'status': 'Active', 'email': 'h.juma@student.ac.tz', 'joined': date(2025, 9, 1)},
    {'id': 1004, 'name': 'Brian Otieno', 'department': 'Electrical Engineering', 'year': 4, 'gpa': 2.9, 'status': 'On Leave', 'email': 'b.otieno@student.ac.tz', 'joined': date(2022, 9, 5)},
    {'id': 1005, 'name': 'Zawadi Mrema', 'department': 'Computer Science', 'year': 3, 'gpa': 3.9, 'status': 'Active', 'email': 'z.mrema@student.ac.tz', 'joined': date(2023, 9, 4)},
    {'id': 1006, 'name': 'Kelvin Chacha', 'department': 'Business Administration', 'year': 2, 'gpa': 3.0, 'status': 'Suspended', 'email': 'k.chacha@student.ac.tz', 'joined': date(2024, 9, 2)},
    {'id': 1007, 'name': 'Asha Kimaro', 'department': 'Health Sciences', 'year': 4, 'gpa': 3.7, 'status': 'Graduated', 'email': 'a.kimaro@student.ac.tz', 'joined': date(2021, 9, 6)},
]

PROFILE = {
    'name': 'Registrar Admin',
    'role': 'System Administrator',
    'email': 'admin@university.ac.tz',
    'phone': '+255 700 000 000',
    'department': "Registrar's Office",
    'joined': date(2021, 1, 11),
}


def _stats():
    """Dashboard statistic cards — built fresh on each request."""
    return [
        {'label': 'Total Students', 'value': len(STUDENTS), 'icon': 'students', 'trend': '+4 this term'},
        {'label': 'Active Courses', 'value': len(COURSES), 'icon': 'courses', 'trend': '2 near capacity'},
        {'label': 'Lecturers', 'value': len(LECTURERS), 'icon': 'lecturers', 'trend': '3 departments'},
        {'label': 'Departments', 'value': len(DEPARTMENTS), 'icon': 'departments', 'trend': 'stable'},
    ]


# ---------------------------------------------------------------------
# Views — each sets 'active' so the navbar/sidebar can highlight itself
# ---------------------------------------------------------------------

def dashboard(request):
    context = {
        'active': 'dashboard',
        'page_title': 'Dashboard',
        'stats': _stats(),
        'recent_students': STUDENTS[:5],
        'courses_near_capacity': [c for c in COURSES if c['enrolled'] / c['capacity'] >= 0.9],
    }
    return render(request, 'portal/dashboard.html', context)


def students(request):
    context = {
        'active': 'students',
        'page_title': 'Students',
        'students': STUDENTS,
    }
    return render(request, 'portal/students.html', context)


def courses(request):
    context = {
        'active': 'courses',
        'page_title': 'Courses',
        'courses': COURSES,
    }
    return render(request, 'portal/courses.html', context)


def lecturers(request):
    context = {
        'active': 'lecturers',
        'page_title': 'Lecturers',
        'lecturers': LECTURERS,
    }
    return render(request, 'portal/lecturers.html', context)


def departments(request):
    context = {
        'active': 'departments',
        'page_title': 'Departments',
        'departments': DEPARTMENTS,
    }
    return render(request, 'portal/departments.html', context)


def profile(request):
    context = {
        'active': 'profile',
        'page_title': 'Profile',
        'profile': PROFILE,
    }
    return render(request, 'portal/profile.html', context)


def settings_view(request):
    context = {
        'active': 'settings',
        'page_title': 'Settings',
    }
    return render(request, 'portal/settings.html', context)
