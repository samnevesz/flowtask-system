import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.manager import create_task

def test_create_task():
    assert create_task("Projeto") == True