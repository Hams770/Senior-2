"""The demo-data script (evaluation/demo/seed_demo.py) fills every screen without errors."""
import importlib.util
from pathlib import Path

from conftest import login

SCRIPT = Path(__file__).resolve().parents[2] / "evaluation" / "demo" / "seed_demo.py"


def test_demo_seed_fills_the_platform(client):
    spec = importlib.util.spec_from_file_location("seed_demo", SCRIPT)
    seed_demo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(seed_demo)
    done = seed_demo.seed(client, login(client, "admin@hm.test"))
    assert done == {"applications": 9, "assessments": 3, "decisions": 1, "feedback": 1}
    hr = login(client, seed_demo.HR[0], seed_demo.HR[1])
    jobs = client.get("/api/jobs", headers=hr).json()
    assert len(jobs) == 3 and all(j["status"] == "published" for j in jobs)
