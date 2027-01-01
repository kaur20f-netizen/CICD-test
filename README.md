# Hello CI/CD World

## Run locally (Linux/macOS)
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements-dev.txt
    python -m pytest
    python app.py        # open http://127.0.0.1:8080

On Windows, use `py -m venv .venv` and `.venv\Scripts\activate`.

## Push to a feature branch
Copy all files, including .gitignore and .dockerignore, into your cloned repository.

    git checkout -b feature/hello-cicd
    git add .
    git commit -m "Add Hello CI/CD web app"
    git push -u origin feature/hello-cicd
