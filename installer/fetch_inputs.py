"""Fetch this game's pinned public build inputs."""
from pathlib import Path
from shared.fetch_inputs import fetch as fetch_shared
ROOT=Path(__file__).resolve().parent

def fetch(lock='inputs.lock.json'):
    return fetch_shared(ROOT,lock)
