import asyncio
import aiohttp
import time
import argparse
import matplotlib.pyplot as plt

BASE_URL = "http://127.0.0.1:8000"

# Sample payload for /predict
predict_payload = {
    "age": 52, "sex": 1, "cp": 0, "trestbps": 125, "chol": 212,
    "fbs": 0, "restecg": 1, "thalach": 168, "exang": 0,
    "oldpeak": 1.0, "slope": 2, "ca": 0, "thal": 2
}

results = {
    "health": [],
    "info": [],
    "predict": [],
    "errors": 0
}

async def test_endpoint(session, i, endpoint, payload=None):
    start = time.time()
    try:
        if payload:
            async with session.post(f"{BASE_URL}{endpoint}", json=payload) as resp:
                await resp.json()
                latency = time.time() - start
                results[endpoint.strip("/")].append(latency)
        else:
            async with session.get(f"{BASE_URL}{endpoint}") as resp:
                await resp.json()
                latency = time.time() - start
                results[endpoint.strip("/")].append(latency)
    except Exception as e:
        results["errors"] += 1
        print(f"Request {i} {endpoint} ERROR: {e}")

async def run_load_test(n_requests, concurrency):
    semaphore = asyncio.Semaphore(concurrency)
    async with aiohttp.ClientSession() as session:

        async def sem_task(i):
            async with semaphore:
                # Cycle through endpoints: health, info, predict
                endpoint = ["/health", "/info", "/predict"][i % 3]
                payload = predict_payload if endpoint == "/predict" else None
                await test_endpoint(session, i, endpoint, payload)

        tasks = [sem_task(i) for i in range(n_requests)]
        start_all = time.time()
        await asyncio.gather(*tasks)
        end_all = time.time()

    print(f"\nTotal requests: {n_requests}, Errors: {results['errors']}, Total time: {end_all-start_all:.2f}s")
    plot_results()

def plot_results():
    fig, axs = plt.subplots(1, 3, figsize=(18,5))
    for i, ep in enumerate(["health","info","predict"]):
        latencies = results[ep]
        if latencies:
            axs[i].hist(latencies, bins=10, color='skyblue', edgecolor='black')
            axs[i].set_title(f"{ep.upper()} latency histogram")
            axs[i].set_xlabel("Seconds")
            axs[i].set_ylabel("Count")
        else:
            axs[i].text(0.5, 0.5, 'No Data', horizontalalignment='center', verticalalignment='center')
            axs[i].set_title(f"{ep.upper()}")
            axs[i].set_xlabel("Seconds")
            axs[i].set_ylabel("Count")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Graphical Load Test for Heart Disease API")
    parser.add_argument("--requests", type=int, default=60, help="Total number of requests")
    parser.add_argument("--concurrency", type=int, default=10, help="Number of concurrent requests")
    args = parser.parse_args()

    asyncio.run(run_load_test(args.requests, args.concurrency))
