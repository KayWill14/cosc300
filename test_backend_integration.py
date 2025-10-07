#!/usr/bin/env python3
"""
Test Backend Integration for WhatIF Model
This script tests the backend integration to ensure the retrained model works properly.
"""

import os
import sys
import requests
import json
from datetime import datetime

# Add the backend directory to Python path
sys.path.append('/home/d4rk_m3ta/Desktop/COSC300 BI Platform/menilinks-bi-platform/backend')

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'menilinks_bi.settings')

import django
django.setup()

from django.conf import settings
from django.test import Client
from django.contrib.auth.models import User

def test_backend_server():
    """Test if the backend server is running"""
    print("🔍 Testing backend server...")
    
    try:
        # Test if server is running on port 8000
        response = requests.get('http://localhost:8000/api/v1/scenarios/ml/model-info/', timeout=5)
        if response.status_code == 200:
            print("✅ Backend server is running")
            return True
        else:
            print(f"⚠️  Backend server responded with status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Backend server is not running")
        print("   Please start the server with: cd backend && python manage.py runserver 0.0.0.0:8000")
        return False
    except Exception as e:
        print(f"❌ Error testing backend server: {str(e)}")
        return False

def test_ml_model_info():
    """Test ML model info endpoint"""
    print("\n🧪 Testing ML model info endpoint...")
    
    try:
        response = requests.get('http://localhost:8000/api/v1/scenarios/ml/model-info/')
        
        if response.status_code == 200:
            data = response.json()
            print("✅ ML model info retrieved successfully")
            print(f"   Profit Model R² Score: {data.get('profit_model', {}).get('r2_score', 'N/A')}")
            print(f"   Duration Model R² Score: {data.get('duration_model', {}).get('r2_score', 'N/A')}")
            return True
        else:
            print(f"❌ ML model info endpoint failed with status {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing ML model info: {str(e)}")
        return False

def test_chrome_price_data():
    """Test chrome price data endpoint"""
    print("\n📊 Testing chrome price data endpoint...")
    
    try:
        response = requests.get('http://localhost:8000/api/v1/scenarios/data/chrome-prices/')
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Chrome price data retrieved successfully")
            print(f"   Total records: {data.get('total_records', 'N/A')}")
            print(f"   Date range: {data.get('date_range', {}).get('start', 'N/A')} to {data.get('date_range', {}).get('end', 'N/A')}")
            min_price = data.get('price_stats', {}).get('min', 0)
            max_price = data.get('price_stats', {}).get('max', 0)
            if isinstance(min_price, (int, float)) and isinstance(max_price, (int, float)):
                print(f"   Price range: R{min_price:.2f} to R{max_price:.2f}")
            else:
                print(f"   Price range: {min_price} to {max_price}")
            return True
        else:
            print(f"❌ Chrome price data endpoint failed with status {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing chrome price data: {str(e)}")
        return False

def test_scenario_analysis():
    """Test scenario analysis endpoint"""
    print("\n🎯 Testing scenario analysis endpoint...")
    
    try:
        # Test data for scenario analysis
        test_scenarios = [
            {
                'name': 'Labor Increase Test',
                'changes': {'Labor_Expense': 0.2},
                'target': 'net_profit'
            },
            {
                'name': 'Price Increase Test', 
                'changes': {'Sale_Price_per_KG': 0.25},
                'target': 'net_profit'
            },
            {
                'name': 'Combined Scenario Test',
                'changes': {
                    'Labor_Expense': 0.15,
                    'Utilities_Expense': 0.1,
                    'Sale_Price_per_KG': 0.2
                },
                'target': 'net_profit'
            }
        ]
        
        for scenario in test_scenarios:
            print(f"   Testing scenario: {scenario['name']}")
            
            response = requests.post(
                'http://localhost:8000/api/v1/ml/whatif/',
                json={
                    'changes': scenario['changes'],
                    'target': scenario['target']
                },
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"     ✅ Scenario analysis successful")
                print(f"     📊 Net Profit: R{data.get('net_profit', 'N/A'):,.2f}")
                print(f"     📊 Project Duration: {data.get('project_duration', 'N/A'):.2f} days")
                print(f"     📊 Total Cost: R{data.get('total_cost', 'N/A'):,.2f}")
            else:
                print(f"     ❌ Scenario analysis failed with status {response.status_code}")
                print(f"     Response: {response.text}")
                return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing scenario analysis: {str(e)}")
        return False

def test_frontend_integration():
    """Test frontend integration"""
    print("\n🖥️  Testing frontend integration...")
    
    try:
        # Check if frontend is running
        response = requests.get('http://localhost:3000', timeout=5)
        if response.status_code == 200:
            print("✅ Frontend is running")
            return True
        else:
            print(f"⚠️  Frontend responded with status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Frontend is not running")
        print("   Please start the frontend with: cd frontend && npm start")
        return False
    except Exception as e:
        print(f"❌ Error testing frontend: {str(e)}")
        return False

def main():
    """Main function to test backend integration"""
    print("🚀 Testing Backend Integration for WhatIF Model")
    print("=" * 60)
    
    tests = [
        ("Backend Server", test_backend_server),
        ("ML Model Info", test_ml_model_info),
        ("Chrome Price Data", test_chrome_price_data),
        ("Scenario Analysis", test_scenario_analysis),
        ("Frontend Integration", test_frontend_integration)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Error in {test_name}: {str(e)}")
            results.append((test_name, False))
    
    # Summary
    print("\n📋 Test Results Summary:")
    print("=" * 60)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n📊 Overall Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Backend integration is working perfectly!")
        return True
    else:
        print("⚠️  Some tests failed. Please check the issues above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
