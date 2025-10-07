#!/usr/bin/env python3
"""
Test script to verify the prediction service is working correctly
"""

import sys
import os

# Add the backend directory to the path
sys.path.append('backend')

# Import the prediction service
from ml_models.prediction_service import prediction_service

def test_prediction():
    """Test the prediction service"""
    print("Testing prediction service...")
    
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
    
    # Get historical stats
    stats = prediction_service.get_historical_stats(task_type, material_status)
    if stats:
        print(f"\nHistorical statistics:")
        print(f"  Total projects: {stats['total_projects']}")
        print(f"  Average duration: {stats['avg_duration']:.1f} days")
        print(f"  Average cost: R{stats['avg_cost']:,.2f}")
        print(f"  Average load count: {stats['avg_load_count']:.1f}")

if __name__ == "__main__":
    test_prediction() 