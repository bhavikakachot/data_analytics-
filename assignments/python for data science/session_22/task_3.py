import asyncio
import time


# Create async function
async def fake_api_call(i):

    await asyncio.sleep(1)

    return i


# Main function
async def main():

    # 1. Sequential Execution
    start = time.perf_counter()

    results1 = []

    for i in range(1, 6):

        result = await fake_api_call(i)

        results1.append(result)

    sequential_time = time.perf_counter() - start

    print("Sequential Results:", results1)
    print("Sequential Time:", round(sequential_time, 2), "seconds")


    # 2. Concurrent Execution
    start = time.perf_counter()

    results2 = await asyncio.gather(
        *(fake_api_call(i) for i in range(1, 6))
    )

    concurrent_time = time.perf_counter() - start

    print("\nConcurrent Results:", results2)
    print("Concurrent Time:", round(concurrent_time, 2), "seconds")


# Run in Jupyter Notebook
await main()