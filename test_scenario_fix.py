#!/usr/bin/env python3
"""
Test script to verify the scenario storage fix.
"""

import requests
import json

def test_scenario_api():
    """Test the scenario API endpoints"""
    print("🧪 Testing Scenario API Fix")
    print("=" * 50)
    
    base_url = "http://localhost:8000/api/v1/scenarios"
    
    # Test 1: List scenarios
    print("\n📋 Test 1: List scenarios")
    try:
        response = requests.get(f"{base_url}/scenarios/")
        if response.status_code == 200:
            data = response.json()
            scenarios = data.get('results', data)
            print(f"✅ Found {len(scenarios)} scenarios")
            
            for i, scenario in enumerate(scenarios[:3]):  # Show first 3
                impact = scenario.get('impact', {})
                print(f"  {i+1}. {scenario['name']}")
                print(f"     Revenue: {impact.get('revenueChange', 0)}%, Profit: {impact.get('profitChange', 0)}%")
        else:
            print(f"❌ Failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 2: Create a test scenario
    print("\n📝 Test 2: Create test scenario")
    test_scenario = {
        "name": "API Test Scenario",
        "description": "Test scenario created via API",
        "scenario_type": "combined",
        "changes": {
            "Sale_Price_per_KG": 0.15,
            "Labor_Expense": -0.10
        }
    }
    
    try:
        response = requests.post(f"{base_url}/scenarios/create/", json=test_scenario)
        if response.status_code == 201:
            data = response.json()
            print(f"✅ Created scenario: {data['id']}")
            print(f"   Impact: Revenue {data['impact']['revenueChange']}%, Profit {data['impact']['profitChange']}%")
        else:
            print(f"❌ Failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n✨ API tests completed!")
    print("\nNow test the frontend:")
    print("1. Open http://localhost:3000")
    print("2. Go to What-If Scenario Analysis")
    print("3. Open browser console (F12)")
    print("4. Look for the debug messages with 🔄, 📡, ✅, 📊 emojis")
    print("5. You should see scenarios with impact data")

if __name__ == "__main__":
    test_scenario_api()
