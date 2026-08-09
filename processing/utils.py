import os

# General utilities for station processing

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)
    return path
