# Simple Flask Web Application

This is a basic Flask web application. It serves a single HTML page.

## Project Structure

- `app.py`: The main Flask application file.
- `requirements.txt`: Lists the Python dependencies for the project.
- `templates/`: Directory containing HTML templates.
    - `index.html`: The main HTML template rendered by the Flask application.

## Setup

To get this project up and running, follow these steps:

1.  **Clone the repository (if applicable):**
    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the application, execute `app.py`:

```bash
python app.py
```

The application will typically be accessible at `http://127.0.0.1:5000` in your web browser.