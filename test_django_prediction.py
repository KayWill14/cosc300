#!/usr/bin/env python3
"""
Test script to simulate Django import and see what prediction service is being used
"""

import sys
import os

# Add the backend directory to the path
sys.path.append('backend')

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'menilinks_bi.settings')

import django
django.setup()

# Import the prediction service the same way Django does
from ml_models.prediction_service import prediction_service

def test_django_prediction():
    """Test the prediction service as imported by Django"""
    print("Testing Django prediction service...")
    
    # Test parameters
    task_type = 'Loading'
    load_count = 10
    material_status = 'Crushed'
    from datetime import datetime
    start_date = datetime(2024, 12, 1)
    
    print(f"Input parameters:")
    print(f"  Task Type: {task_type}")
    print(f"  Load Count: {load_count}")
    print(f"  Material Status: {material_status}")
    print(f"  Start Date: {start_date}")
    print()
    
    # Make prediction
    duration, cost = prediction_service.predict_project(task_type, load_count, material_status, start_date)
    
    print(f"Prediction results:")
    print(f"  Duration: {duration} days")
    print(f"  Cost: R{cost:,.2f}")
    
    # Check if models are loaded
    print(f"\nModel status:")
    print(f"  Duration model loaded: {prediction_service.duration_model is not None}")
    print(f"  Cost model loaded: {prediction_service.cost_model is not None}")

if __name__ == "__main__":
    test_django_prediction() 