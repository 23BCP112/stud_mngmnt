# Student Management System

A beginner-friendly Python Student Management System with a CI/CD pipeline using GitHub Actions.

## Features
- Add student
- View students
- Search student
- Update student
- Delete student
- Calculate percentage and grade
- Store records in JSON
- Automated tests with pytest
- GitHub Actions CI/CD

## Project Structure

Student_Management_System/
├── main.py
├── students.json
├── README.md
├── requirements.txt
├── test_main.py
└── .github/
    └── workflows/
        └── python-ci.yml

## Run Locally

```bash
python main.py
```

## Run Tests

```bash
pip install pytest
pytest
```

## CI/CD

Push the project to GitHub. Every push or pull request to `main` runs:
1. Checkout code
2. Set up Python
3. Install pytest
4. Run tests
5. Check syntax
6. Build the project
7. Upload the build artifact
