import asyncio
import aiohttp
import time
import argparse

BASE_URL = "http://127.0.0.1:8000"

# Sample payload
payload = {
    "age": 52, "sex": 1, "cp": 0, "trestbps": 125, "chol": 212,
    "fbs": 0, "restecg": 1, "thalach": 168, "exang": 0,
    "oldpeak": 1.0, "slope": 2, "ca": 0, "thal": 2
}

async def make_request(session, i, results):
    start = time.time()
    async with session.post(f"{BASE_URL}/predict", json=payload) as resp:
        data = await resp.json()
        end = time.time()
        latency = end - start
        results.append(latency)
        print(f"Request {i}: status={resp.status}, prediction={data['prediction']}, latency={latency:.3f}s")

async def run_load_test(n_requests, concurrency):
    results = []
    semaphore = asyncio.Semaphore(concurrency)

    async with aiohttp.ClientSession() as session:

        async def sem_task(i):
            async with semaphore:
                await make_request(session, i, results)

        tasks = [sem_task(i) for i in range(n_requests)]
        start_all = time.time()
        await asyncio.gather(*tasks)
        end_all = time.time()

    print("\n================ LOAD TEST SUMMARY ================")
    print(f"Total requests       : {n_requests}")
    print(f"Concurrency level    : {concurrency}")
    print(f"Total time           : {end_all - start_all:.2f} seconds")
    print(f"Average latency      : {sum(results)/len(results):.3f} seconds")
    print(f"Fastest request      : {min(results):.3f} seconds")
    print(f"Slowest request      : {max(results):.3f} seconds")
    print("=================================================\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Parameterized Load Test for Heart Disease API")
    parser.add_argument("--requests", type=int, default=50, help="Total number of requests")
    parser.add_argument("--concurrency", type=int, default=10, help="Number of concurrent requests")
    args = parser.parse_args()

    asyncio.run(run_load_test(args.requests, args.concurrency))
