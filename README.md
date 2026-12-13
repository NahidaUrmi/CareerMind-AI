# CareerMind AI
### AI-Powered Career Guidance and Resume Analyzer

CareerMind AI is an AI-powered career guidance web application designed to help university students and fresh graduates identify suitable career paths based on their skills and resume information.

The system analyzes user-provided skills or uploaded PDF resumes and recommends relevant career roles by comparing their skills with predefined career requirements.

## Live Deployment

- **Frontend (Vercel):** https://careermind-ai-frontend.vercel.app/
- **Backend (Render):** https://careermind-ai-saal.onrender.com
- **API Documentation (Swagger):** https://careermind-ai-saal.onrender.com/docs
- **Health Check:** https://careermind-ai-saal.onrender.com/health

## Features

- **Skill-Based Career Recommendation:** Recommends suitable career roles based on manually entered skills.
- **Resume Analysis:** Upload a PDF resume and automatically extract skills.
- **Skill Matching:** Identifies matched and missing skills for each career role.
- **Match Score:** Calculates a skill coverage percentage for each recommended role.
- **Analysis History:** Stores previous analyses using an SQLite database.
- **User-Friendly Interface:** Simple and responsive web interface.

## Technologies Used

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| AI/NLP | Skill Matching and Text Processing |
| PDF Processing | PyMuPDF |
| Database | SQLite |
| API Documentation | Swagger UI |
| Version Control | Git, GitHub |
| Deployment | Vercel, Render |

## Project Structure

```text
CareerMind-AI/
│
├── ai_engine/
│   └── career_recommender.py
│
├── backend/
│   └── app/
│       ├── database/
│       │   └── database.py
│       ├── routes/
│       │   ├── __init__.py
│       │   └── main.py
│       └── schemas.py
│
├── data/
│   └── career_roles.json
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── screenshots/
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/NahidaUrmi/CareerMind-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd CareerMind-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Backend Server

```bash
uvicorn app.routes.main:app --app-dir backend --reload --reload-dir backend
```

### 7. Access the Application

- API: http://127.0.0.1:8000
- API Documentation: http://127.0.0.1:8000/docs

To use the frontend locally, open `frontend/index.html` with VS Code Live Server.

## Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| GET | `/health` | Check API status |
| POST | `/careers/recommend` | Get career recommendations |
| POST | `/resume/analyze` | Analyze an uploaded PDF resume |
| GET | `/history` | Retrieve analysis history |

## How It Works

1. Users enter their skills manually or upload a PDF resume.
2. The system extracts skills from the uploaded resume when applicable.
3. Extracted or manually entered skills are compared with predefined career requirements.
4. The system calculates a skill coverage percentage.
5. Career recommendations are displayed with matched and missing skills.
6. Analysis results are stored in an SQLite database.

**Note:** The match score represents the percentage of predefined required skills matched. It is not a probability of getting hired.

## Future Improvements

- Integration with larger career and job datasets.
- Advanced NLP-based skill extraction.
- Personalized learning and course recommendations.
- Integration with real-world job opportunities.
- User authentication and personalized career profiles.

## Author

**Nahida Urmi**

Computer Science | AI & Machine Learning Enthusiast

GitHub: [@NahidaUrmi](https://github.com/NahidaUrmi)

---

## Screenshots

### Homepage
![Homepage](screenshots/homepage.png)

### Manual Skill Input
![Manual Input](screenshots/manual-input.png)

### Career Recommendations
![Manual Result](screenshots/manual-result.png)

### Resume Upload
![Resume Upload](screenshots/resume-upload.png)

### Resume Analysis Result
![Resume Result](screenshots/resume-result.png)

### Analysis History
![Analysis History](screenshots/analysis-history.png)

### API Documentation
![API Docs](screenshots/api-docs.png)
