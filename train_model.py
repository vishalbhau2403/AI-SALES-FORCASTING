"""
Model Training & Benchmarking Interface
Maintains CLI backwards compatibility and invokes the enterprise training pipeline.
"""
import sys
import os

# Ensure project root is in sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.model_trainer import train_and_benchmark

def train_and_evaluate_all():
    return train_and_benchmark()

if __name__ == "__main__":
    train_and_benchmark()
