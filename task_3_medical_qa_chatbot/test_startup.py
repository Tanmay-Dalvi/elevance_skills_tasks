import streamlit as st
import json
import os
from sentence_transformers import SentenceTransformer

print("Testing imports...")
try:
    import torch
    print("Torch imported successfully.")
except ImportError:
    print("Torch NOT found.")

try:
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("Model loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")

try:
    file_path = os.path.join(os.getcwd(), "medquad_sample.json")
    with open(file_path, "r") as f:
        data = json.load(f)
    print(f"Data loaded successfully: {len(data)} items.")
except Exception as e:
    print(f"Error loading data: {e}")

print("Test complete.")
