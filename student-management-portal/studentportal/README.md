# Student Management Portal — Advanced Django Templates (GROUP 2) ISM 

A Django project demonstrating template inheritance, includes, filters,
tags, and static file handling. Data is hardcoded in `portal/views.py`
(we include the use of database in this project but was optional)

## Run it

```bash
pip install django
cd studentportal
python manage.py migrate      # only needed for Django's own admin/auth tables
python manage.py runserver
```

Visit http://127.0.0.1:8000/

Pages: Dashboard `/`, Students `/students/`, Courses `/courses/`,
Lecturers `/lecturers/`, Departments `/departments/`, Profile `/profile/`,
Settings `/settings/`.

## organization of folders and the reason of that organization.

```
studentportal/          project-level config — settings, root urls.py, wsgi/asgi
    settings.py          INSTALLED_APPS, TEMPLATES, STATIC_URL config
    urls.py               thin — just includes the app's urls.py

portal/                 the app — a real Django project can have several
    views.py              one view function per page; hardcoded sample data
    urls.py                app_name='portal', so every URL is namespaced
                            (portal:dashboard, portal:students, ...)
    templatetags/
        portal_extras.py   custom filters: status_badge, capacity_percent, initials
    templates/portal/
        base.html           the base template — layout shell + {% block %}s
        includes/            partials included by base.html on every page
            header.html         search bar + profile chip
            navbar.html         breadcrumb + "record viewed" timestamp
            sidebar.html        primary vertical nav, highlights active page
            footer.html         copyright + links
        dashboard.html       {% extends 'portal/base.html' %} + overrides blocks
        students.html, courses.html, lecturers.html, departments.html,
        profile.html, settings.html
    static/portal/
        css/style.css        one shared stylesheet
        js/script.js          mobile menu, settings toggles, table filter
        images/crest.svg      the sidebar logo
```

## Reasons we use`templates/portal/` because Django looks up
templates by relative path across *all* installed apps' `templates/`
folders. If two apps both had a `templates/base.html`.
(`templates/portal/...`) avoids that collision — this is the standard
production convention.

*** Concept → file map ,,,this is used for the demonstration.

| Concept | Where to show it |
| Base template | `templates/portal/base.html` |
| Blocks | `{% block content %}`in `base.html`; overridden in `dashboard.html` |
| Extending | `{% extends 'portal/base.html' %}` — first line in every page template |
| Including | `{% include 'portal/includes/sidebar.html' %}`. in `base.html` |
| Template inheritance vs. include | "Peer teaching notes"|
| Built-in filters | `\|date`, `\|floatformat`, `\|length`, `\|default` — throughout|
| Custom filters | `portal_extras.py`, loaded with `{% load portal_extras %}` 
| Built-in tags | `{% for %}`, `{% if %}/{% elif %}/{% else %}`, `{% url %}`, `{% now %}`, `{% empty %}` |
| URL tag | `{% url 'portal:students' %}` in `sidebar.html` — never hardcode `/students/` |
| Static files | `{% load static %}` + `{% static 'portal/css/style.css' %}` in `base.html` |
| Navigation highlighting | `sidebar.html`: `{% if active == 'students' %}sidebar__link--active{% endif %}`, driven by `context['active']` set in each view |
| Dynamic tables | `{% for %}` loops over `students`, `courses`, in each template |
| Dynamic statistics cards | `dashboard.html` loops over `stats` (built in `views.py`) |

***Teaching notes
**Reason behind template inheritance matters.,,, Without it, the `<html>`, sidebar,
header, and footer markup would be copy-pasted into all 7 page templates.
Change the sidebar once and you'd need to edit it in 7 places — and
they will drift out of sync. With `base.html` + `{% block %}`, every
page only contains what's unique to it.

##`{% include %}` vs `{% extends %}`.
- `{% extends %}` **is used to inherit the structure of a parent template, making it easy to maintain a consistent layout across multiple pages.
  `{% block %}` regions. Use it for whole-page layout.
- `{% include %}`inserts another template into the current page wherever it is needed. It is useful for reusable components such as headers, navigation bars, sidebars, footers, or table rows. These components are independent sections, so they are included rather than extended.
  This project's `sidebar.html`, `header.html`, `navbar.html`, and
  `footer.html` are all includes, not extended templates, because
  they're components, not page skeletons.

*Common template tags used are:*`{% extends %}`, `{% include %}`,
`{% block %}`/`{% endblock %}`, `{% for %}`/`{% empty %}`/`{% endfor %}`,
`{% if %}`/`{% elif %}`/`{% else %}`/`{% endif %}`, `{% url %}`,
`{% load %}`, `{% static %}`, `{% now %}`.

**Common template filters used are:**`|date`, `|floatformat`,
`|length`, `|default`, plus the custom `|status_badge`,
`|capacity_percent`, `|initials` in `portal_extras.py`.

**How static files are configured:** `STATIC_URL = 'static/'` in
`settings.py`; Django's `staticfiles` app auto-discovers each installed
app's `static/` folder in dev. Templates never hardcode a static path —
they always go through `{% static %}` so the URL stays correct if
`STATIC_URL` or the storage backend changes later.

###Member participated

1.Baraka Samwel John  34419/T.2024

2.Elitruda Robart Makupa 34204/T.2024

3.Denice Muganyizi boniphace
32367/T.2024

4.Simwata Chrispin Mwansanga 
34383/T.2024

5.Aidanus Rutakyamilwa Ignati 33792/T.2024

6.Irene Tumaini Mushi
34495/T.2024 

7.Rozalia Nyamkubi Mayaya
33837/T.2024

8.Ashirafu saidi musa
34241/T.2024

9.Tamira Hija Kipeleka 
33283/T.2024

10.Avith Fredrick Mbuya 
32256/T.2023
