# Study Style Web App

This Flask-based web application helps users identify and explore the learning
style that suits them best. It offers a short quiz and four mini-tool pages
(Visual, Auditory, Reading/Writing, Kinesthetic) containing study aids and
trackers.

## Structure

- `webby.py` &mdash; main Flask app with route handlers and result logic.
- `templates/` &mdash; HTML templates for pages, all styled with a shared CSS.
- `static/` &mdash; CSS and JavaScript assets used across the site.

## Features

1. **Landing page** with navigation to quiz and style tools.
2. **Quiz**: six questions plus a tie-breaker; computes the dominant style.
3. **Results page**: displays recommendations and links back home or to the
   appropriate style page.
4. **Four tool pages**: interactive utilities tailored to each learning style.
5. Styles and layout are handled via `static/style.css`, using the Poppins
   font for a clean appearance.

## Running Locally

1. Create and activate a Python virtual environment (example using venv):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies (Flask is the only requirement at the moment):
   ```powershell
   pip install flask
   ```
3. Start the development server:
   ```powershell
   python webby.py
   ```
   Then navigate to `http://127.0.0.1:5000` in a browser.

## Deployment

You can deploy the app to any service that supports Python/Flask. For a hackathon
or demo, consider using Heroku, Render, Azure Web Apps, or PythonAnywhere. Make
sure to include `requirements.txt` and a `Procfile` if deploying to Heroku.

## Documentation

Each view function in `webby.py` now includes a docstring describing its
purpose and behavior. Refer to them with tools like Sphinx or pydoc if you need
a quick reference.

## License

(choose an appropriate license or leave blank)
