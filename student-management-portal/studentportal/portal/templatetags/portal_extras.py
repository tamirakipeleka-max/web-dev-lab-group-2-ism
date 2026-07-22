"""
Custom template filters for the Student Management Portal.

Load in any template with:  {% load portal_extras %}

These sit alongside Django's built-in filters (|upper, |date, |default,
|floatformat, |truncatewords ...) to show group members how to write
their own when a built-in one doesn't cover what's needed.
"""
from django import template

register = template.Library()


@register.filter(name='status_badge')
def status_badge(status):
    """
    Maps a status string to a Bootstrap-free CSS badge class.
    Usage: {{ student.status|status_badge }}
    """
    mapping = {
        'active': 'badge badge-active',
        'on leave': 'badge badge-warning',
        'graduated': 'badge badge-info',
        'suspended': 'badge badge-danger',
        'full': 'badge badge-danger',
        'open': 'badge badge-active',
    }
    return mapping.get(str(status).lower(), 'badge')


@register.filter(name='capacity_percent')
def capacity_percent(enrolled, capacity):
    """
    Returns enrolled/capacity as a whole-number percentage.
    Usage: {{ course.enrolled|capacity_percent:course.capacity }}
    """
    try:
        enrolled = float(enrolled)
        capacity = float(capacity)
        if capacity == 0:
            return 0
        return round((enrolled / capacity) * 100)
    except (TypeError, ValueError, ZeroDivisionError):
        return 0


@register.filter(name='initials')
def initials(full_name):
    """
    Turns 'Amina Hassan' into 'AH' for avatar placeholders.
    Usage: {{ lecturer.name|initials }}
    """
    parts = str(full_name).split()
    return ''.join(p[0].upper() for p in parts[:2]) if parts else '?'
