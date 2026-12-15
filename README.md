# Backend Calculator 🧮

A simple full-stack calculator built using Python, FastAPI, HTML, CSS and JavaScript.

## Features

- Addition
- Subtraction
- Multiplication
- Division
- Frontend and backend communication
- JSON data exchange through HTTP POST requests

## Technologies Used

- **Python** – Backend programming
- **FastAPI** – API development
- **HTML** – Webpage structure
- **CSS** – Styling
- **JavaScript** – Frontend functionality

## Project Structure

```text
backend_calculator/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js
```

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate into the project

```bash
cd backend_calculator
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the backend

```bash
python -m uvicorn main:app --reload
```

### 7. Open the frontend

Open `frontend/index.html` using VS Code Live Server.
