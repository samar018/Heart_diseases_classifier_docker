import requests
import asyncio
import aiohttp
import pytest

BASE_URL = "http://127.0.0.1:8000"

payload = {
    "age": 52, "sex": 1, "cp": 0, "trestbps": 125, "chol": 212,
    "fbs": 0, "restecg": 1, "thalach": 168, "exang": 0,
    "oldpeak": 1.0, "slope": 2, "ca": 0, "thal": 2
}

# ===============================
# Sync Tests
# ===============================
def test_health_sync():
    resp = requests.get(f"{BASE_URL}/health")
    assert resp.status_code == 200
    assert "status" in resp.json()

def test_info_sync():
    resp = requests.get(f"{BASE_URL}/info")
    assert resp.status_code == 200
    data = resp.json()
    assert "model_name" in data
    assert "input_features" in data

def test_predict_sync():
    resp = requests.post(f"{BASE_URL}/predict", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert "prediction" in data

# ===============================
# Async Tests
# ===============================
async def make_prediction(session, payload):
    async with session.post(f"{BASE_URL}/predict", json=payload) as resp:
        data = await resp.json()
        return resp.status, data

@pytest.mark.asyncio
async def test_health_async():
    async with aiohttp.ClientSession() as session:
        async with session.get(f"{BASE_URL}/health") as resp:
            assert resp.status == 200
            data = await resp.json()
            assert "status" in data

@pytest.mark.asyncio
async def test_info_async():
    async with aiohttp.ClientSession() as session:
        async with session.get(f"{BASE_URL}/info") as resp:
            assert resp.status == 200
            data = await resp.json()
            assert "model_name" in data
            assert "input_features" in data

@pytest.mark.asyncio
async def test_predict_async():
    async with aiohttp.ClientSession() as session:
        status, data = await make_prediction(session, payload)
        assert status == 200
        assert "prediction" in data
