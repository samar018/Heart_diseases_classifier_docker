# FastAPI ML Model Serving App

This project is a FastAPI app scaffolded to serve a machine learning model.

## Getting Started

1. Create and activate a virtual environment:
   - Windows: `python -m venv env && .\env\Scripts\activate`
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Place your trained model in the `model/` directory as `your_model.joblib` (or update the path in `main.py`).
4. Run the app:
   - `uvicorn app.main:app --reload`

## Project Structure
- `app/` - Main application code
  - `main.py` - FastAPI entry point and ML model loading
  - `models/` - Pydantic/DB models
  - `routes/` - API routes
  - `schemas/` - Request/response schemas
- `requirements.txt` - Python dependencies
- `README.md` - Project instructions
