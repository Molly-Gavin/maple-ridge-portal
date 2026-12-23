# Maple Ridge Patient Portal

A patient portal for a fictional family medicine clinic, built with Python and Django. Patients can log in and send secure messages to their care team. Staff can read and reply to messages from every patient.

> **Note:** Maple Ridge Family Medicine is a fictional clinic. All names and data are made up. This project is a portfolio demo and holds no real patient information.

## Features

* **Public pages:** home, services, and providers. Providers are stored in the database and managed by staff on the admin page.
* **User accounts with two roles:** patient and staff, using a custom Django user model.
* **Login and logout** with Django's built in authentication.
* **Role based dashboard:** patients and staff see different tools after logging in.
* **Secure messaging:** patients start conversations, and staff and patients reply back and forth.
* **Access control:** a patient can only open their own conversations. Opening another patient's conversation returns a 404 page.
* **Success messages** after sending a message or reply.
* **Custom 404 page**, a favicon, and a layout that works on phones.

## Built with

* Python 3
* Django 6
* SQLite
* HTML and CSS (no CSS framework)

## Testing

### Automated tests

The project has 10 automated tests, written with Django's test framework. They check that:

* Logged out visitors are sent to the login page
* Patients can view their own conversations
* Patients **cannot** view another patient's conversation
* A patient's inbox only lists their own conversations
* Staff can view any conversation
* Patients can start a new conversation
* Empty messages are rejected
* Staff cannot start new conversations
* Staff replies are saved
* Missing pages show the custom 404 page

To confirm the access control test works, I turned off the security check on purpose and ran the tests. The test failed as expected. Then I turned the check back on.

### Manual testing

* Tested each role (patient, a second patient, and staff) by hand, using a checklist for each feature
* Used two browser windows (one normal, one Incognito) to test patient and staff conversations side by side
* Tested phone layouts with Chrome's device toolbar

### Lighthouse and accessibility

I ran Chrome Lighthouse on the home and login pages and fixed what it found:

* Missing `<!DOCTYPE html>` and `lang` attribute
* Missing meta description
* Missing favicon (it caused a console error)

Both pages now score 100 in Performance, Accessibility, Best Practices, and SEO. Automated tools only catch some accessibility problems, so I also checked keyboard navigation and form labels by hand.

Accessibility choices in the code:

* Skip link for keyboard users
* Every form field has a label
* Visible focus outline on form fields
* The menu marks the current page with `aria-current`
* Success notes use `role="status"` so screen readers announce them
* Color contrast meets WCAG guidelines

## Run it on your computer

You need Python 3.12 or newer.

```
git clone https://github.com/Molly-Gavin/maple-ridge-portal.git
cd maple-ridge-portal
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd src
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000 in your browser. Log in at http://127.0.0.1:8000/admin to create patient and staff accounts.

To run the tests:

```
python manage.py test
```

## What I learned

* How Django connects models, views, templates, and URLs
* How to build a custom user model with roles
* How to protect pages so users only see their own data
* How to write automated tests, including tests for security rules
* How to read Lighthouse reports and decide which findings matter
* How to use Git and GitHub to save and share my work

## Next steps

* Appointment requests that staff can confirm
* Visit summaries written by staff
* Unread message counts
* Putting the site online so people can try it