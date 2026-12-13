"""
Google Forms Gradual Escalation Stress Test Protocol
Simulates concurrent participant submissions to verify capacity and stability.
"""

import random
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

ACTION_URL = "https://docs.google.com/forms/d/e/YOUR_FORM_ID/formResponse"

ENTRY_MAP = {
    f"q{i}": f"entry.{1000000 + i}" for i in range(1, 11)
}

OPTIONS = ["Option 1", "Option 2", "Option 3", "Option 4", "Option 5"]


def generate_random_payload(sim_id: int) -> dict[str, str]:
    """Generate a synthetic Likert response payload for a simulated participant."""
    return {entry_code: random.choice(OPTIONS) for entry_code in ENTRY_MAP.values()}


def submit_single(sim_id: int) -> tuple[int, int, float, str | None]:
    """Submit a single simulated response and return (sim_id, status, latency_s, error)."""
    payload = generate_random_payload(sim_id)
    encoded = urllib.parse.urlencode(payload).encode("utf-8")
    req = urllib.request.Request(
        ACTION_URL,
        data=encoded,
        headers={"User-Agent": f"PsychologySurveyStressTest/1.0 (Subject-{sim_id})"},
    )
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            return (sim_id, response.status, time.time() - t0, None)
    except urllib.error.HTTPError as exc:
        return (sim_id, exc.code, time.time() - t0, str(exc))
    except Exception as exc:
        return (sim_id, 0, time.time() - t0, str(exc))


def run_tier(num_requests: int, max_workers: int, tier_name: str) -> bool:
    """Execute a concurrent stress-test tier and print throughput/latency metrics."""
    print(f"\n[START] {tier_name.upper()}: {num_requests} SUBMISSIONS ({max_workers} WORKERS)")
    start_time = time.time()
    results = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(submit_single, i + 1) for i in range(num_requests)]
        for future in as_completed(futures):
            results.append(future.result())

    total_time = time.time() - start_time
    success_count = sum(1 for r in results if r[1] == 200)
    failed_count = len(results) - success_count
    latencies = [r[2] for r in results]
    avg_latency = sum(latencies) / len(latencies) if latencies else 0.0

    print(f"Total Requests: {num_requests} | HTTP 200: {success_count} | Failed: {failed_count}")
    print(f"Elapsed: {total_time:.2f}s | Throughput: {num_requests / total_time:.1f} req/s")
    print(f"Avg Latency: {avg_latency * 1000:.0f} ms")
    return success_count == num_requests


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    name = sys.argv[3] if len(sys.argv) > 3 else "Tier 1"
    run_tier(count, workers, name)
