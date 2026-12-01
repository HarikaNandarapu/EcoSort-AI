# EcoSort AI
Integrated Generative AI + Soft Computing mini-project.

## Run backend (Windows)
```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Backend runs at http://127.0.0.1:5000

## Run frontend (new terminal)
```powershell
cd frontend
npm install
npm run dev
```
Open http://localhost:5173

Requires Python 3.10+ and Node.js 18+. The project includes a demo waste classifier, a fuzzy-rule priority engine, and a Genetic Algorithm route optimizer. Demo collection coordinates are illustrative. A real GenAI API can be configured later using `backend/.env.example`; without credentials, the app runs in demo mode.
