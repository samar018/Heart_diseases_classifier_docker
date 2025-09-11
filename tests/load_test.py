# tests/load_test.py
import asyncio
import aiohttp
import time

BASE_URL = "http://127.0.0.1:8000"

# Sample payload
payload = {
    "age": 52, "sex": 1, "cp": 0, "trestbps": 125, "chol": 212,
    "fbs": 0, "restecg": 1, "thalach": 168, "exang": 0,
    "oldpeak": 1.0, "slope": 2, "ca": 0, "thal": 2
}

# Number of concurrent requests
n_requests = 50

async def make_request(session, i):
    async with session.post(f"{BASE_URL}/predict", json=payload) as resp:
        data = await resp.json()
        print(f"Request {i}: status={resp.status}, prediction={data['prediction']}")

async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [make_request(session, i) for i in range(n_requests)]
        start = time.time()
        await asyncio.gather(*tasks)
        end = time.time()
        print(f"\nCompleted {n_requests} requests in {end-start:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())
