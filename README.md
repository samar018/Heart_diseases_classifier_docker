# Heart Disease Classification API

A FastAPI project to predict heart disease using a trained RandomForest model.

---

## Project Structure

```
heart_diseases_classification_fastapi/
│
├─ app/
│   ├─ main.py
│   ├─ schemas/
│   └─ ...
├─ model/
│   └─ heart_model.joblib
├─ tests/
│   ├─ test_heart_api.py
│   ├─ load_test.py
│   └─ ...
├─ data/
│   └─ heart.csv
├─ requirements.txt
└─ README.md
```

---

## Installation

1. Clone the repository:

```bash
git clone <your-repo-url>
cd heart_diseases_classification_fastapi
```

2. Create and activate virtual environment:

```bash
python -m venv env
# Windows
env\Scripts\activate
# Linux/Mac
source env/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the API

```bash
uvicorn app.main:app --reload
```

- The API will run at `http://127.0.0.1:8000`

---

## Endpoints

### Health Check

```
GET /health
```

Response:

```json
{
  "status": "API is running"
}
```

### Model Info

```
GET /info
```

Response:

```json
{
  "model_name": "Heart Disease Prediction Model",
  "model_type": "<class 'sklearn.ensemble._forest.RandomForestClassifier'>",
  "input_features": ["age", "sex", "cp", "trestbps", "chol", "fbs", "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal"],
  "output": "0 = No heart disease, 1 = Heart disease"
}
```

### Predict

```
POST /predict
```

Payload example:

```json
{
  "age": 52,
  "sex": 1,
  "cp": 0,
  "trestbps": 125,
  "chol": 212,
  "fbs": 0,
  "restecg": 1,
  "thalach": 168,
  "exang": 0,
  "oldpeak": 1.0,
  "slope": 2,
  "ca": 0,
  "thal": 2
}
```

Response:

```json
{
  "prediction": 1
}
```

---

## Testing

### Run unit tests

```bash
pytest -v tests/test_heart_api.py
```

- Includes **sync and async tests** for all endpoints.

### Load Testing

1. Simple load test:

```bash
python tests/load_test.py
```

2. Parameterized load test:

```bash
python tests/load_test_param.py --requests 100 --concurrency 20
```

3. Graphical load test (latency histogram + summary):

```bash
python tests/load_test_graphical.py --requests 120 --concurrency 20
```

> ⚠️ For graphical load test, install matplotlib:

```bash
pip install matplotlib
```

---

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn
- scikit-learn
- pandas
- joblib
- aiohttp
- pytest
- matplotlib (for graphical load test)

---

## Notes

- Make sure the model (`heart_model.joblib`) exists in `model/` folder at root.
- Update `requirements.txt` after installing new packages:

```bash
pip freeze > requirements.txt
```

- README.md must be maintained manually; automatic updates are not supported.