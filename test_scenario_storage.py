#!/usr/bin/env python3
"""
Test script for scenario storage and synchronization system.
This script tests the CRUD operations for scenarios to ensure proper backend storage.
"""

import requests
import json
import time
from datetime import date, timedelta

# Configuration
BASE_URL = "http://localhost:8000/api/v1/scenarios"
HEADERS = {
    'Content-Type': 'application/json'
}

def test_scenario_crud():
    """Test complete CRUD operations for scenarios"""
    print("🧪 Testing Scenario Storage and Synchronization System")
    print("=" * 60)
    
    # Test data
    test_scenarios = [
        {
            "name": "Cost Optimization Test",
            "description": "Reduce operational costs to improve profitability",
            "scenario_type": "combined",
            "changes": {
                "Labor_Expense": -0.15,
                "Utilities_Expense": -0.10,
                "Maintenance_Expense": -0.20,
                "Admin_Expense": -0.10
            }
        },
        {
            "name": "Price Increase Test",
            "description": "Increase selling prices to boost revenue",
            "scenario_type": "combined",
            "changes": {
                "Sale_Price_per_KG": 0.20,
                "Cost_Price_per_KG": 0.05
            }
        },
        {
            "name": "Volume Expansion Test",
            "description": "Increase production volume",
            "scenario_type": "combined",
            "changes": {
                "Quantity_KG": 0.30,
                "Labor_Expense": 0.15,
                "Utilities_Expense": 0.20
            }
        }
    ]
    
    created_scenarios = []
    
    # Test 1: Create scenarios
    print("\n📝 Test 1: Creating scenarios...")
    for i, scenario_data in enumerate(test_scenarios, 1):
        try:
            response = requests.post(f"{BASE_URL}/scenarios/create/", 
                                   headers=HEADERS, 
                                   json=scenario_data)
            
            if response.status_code == 201:
                created_scenario = response.json()
                created_scenarios.append(created_scenario)
                print(f"✅ Scenario {i} created: {created_scenario['name']} (ID: {created_scenario['id']})")
                print(f"   Impact: Revenue {created_scenario.get('impact', {}).get('revenueChange', 0)}%, "
                      f"Profit {created_scenario.get('impact', {}).get('profitChange', 0)}%")
            else:
                print(f"❌ Failed to create scenario {i}: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"❌ Error creating scenario {i}: {e}")
    
    if not created_scenarios:
        print("❌ No scenarios were created. Cannot continue with tests.")
        return False
    
    # Test 2: List all scenarios
    print(f"\n📋 Test 2: Listing all scenarios...")
    try:
        response = requests.get(f"{BASE_URL}/scenarios/", headers=HEADERS)
        
        if response.status_code == 200:
            scenarios = response.json()
            if isinstance(scenarios, dict) and 'results' in scenarios:
                scenarios = scenarios['results']
            
            print(f"✅ Found {len(scenarios)} scenarios in backend")
            for scenario in scenarios:
                print(f"   - {scenario['name']} (ID: {scenario['id']})")
                print(f"     Impact: Revenue {scenario.get('impact', {}).get('revenueChange', 0)}%")
        else:
            print(f"❌ Failed to list scenarios: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"❌ Error listing scenarios: {e}")
    
    # Test 3: Get specific scenario
    print(f"\n🔍 Test 3: Getting specific scenario...")
    if created_scenarios:
        scenario_id = created_scenarios[0]['id']
        try:
            response = requests.get(f"{BASE_URL}/scenarios/{scenario_id}/", headers=HEADERS)
            
            if response.status_code == 200:
                scenario = response.json()
                print(f"✅ Retrieved scenario: {scenario['name']}")
                print(f"   Description: {scenario['description']}")
                print(f"   Changes: {scenario.get('changes', {})}")
                print(f"   Impact: {scenario.get('impact', {})}")
            else:
                print(f"❌ Failed to get scenario: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"❌ Error getting scenario: {e}")
    
    # Test 4: Run scenario analysis
    print(f"\n⚡ Test 4: Running scenario analysis...")
    if created_scenarios:
        scenario_id = created_scenarios[0]['id']
        try:
            response = requests.post(f"{BASE_URL}/scenarios/{scenario_id}/run/", 
                                   headers=HEADERS)
            
            if response.status_code == 200:
                results = response.json()
                print(f"✅ Analysis completed for scenario: {created_scenarios[0]['name']}")
                print(f"   Status: {results.get('status', 'unknown')}")
                if 'results' in results:
                    print(f"   Results available: {bool(results['results'])}")
            else:
                print(f"❌ Failed to run analysis: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"❌ Error running analysis: {e}")
    
    # Test 5: Delete scenario
    print(f"\n🗑️ Test 5: Deleting scenario...")
    if created_scenarios:
        scenario_to_delete = created_scenarios[-1]  # Delete the last created scenario
        scenario_id = scenario_to_delete['id']
        
        try:
            response = requests.delete(f"{BASE_URL}/scenarios/{scenario_id}/delete/", 
                                     headers=HEADERS)
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Scenario deleted: {result.get('message', 'Success')}")
                
                # Verify deletion by trying to get the scenario
                verify_response = requests.get(f"{BASE_URL}/scenarios/{scenario_id}/", headers=HEADERS)
                if verify_response.status_code == 404:
                    print(f"✅ Deletion verified: Scenario {scenario_id} no longer exists")
                else:
                    print(f"⚠️ Warning: Scenario {scenario_id} still exists after deletion")
                    
            else:
                print(f"❌ Failed to delete scenario: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"❌ Error deleting scenario: {e}")
    
    # Test 6: Final verification
    print(f"\n🔍 Test 6: Final verification...")
    try:
        response = requests.get(f"{BASE_URL}/scenarios/", headers=HEADERS)
        
        if response.status_code == 200:
            scenarios = response.json()
            if isinstance(scenarios, dict) and 'results' in scenarios:
                scenarios = scenarios['results']
            
            remaining_count = len(scenarios)
            expected_count = len(created_scenarios) - 1  # We deleted one
            
            print(f"✅ Final scenario count: {remaining_count}")
            print(f"   Expected: {expected_count}")
            
            if remaining_count == expected_count:
                print("✅ Scenario synchronization working correctly!")
            else:
                print("⚠️ Warning: Scenario count mismatch")
                
            # List remaining scenarios
            print("\nRemaining scenarios:")
            for scenario in scenarios:
                print(f"   - {scenario['name']} (ID: {scenario['id']})")
                
        else:
            print(f"❌ Failed to verify scenarios: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"❌ Error in final verification: {e}")
    
    print("\n" + "=" * 60)
    print("🏁 Scenario storage and synchronization test completed!")
    return True

def test_model_parameters():
    """Test model parameters endpoint"""
    print("\n🔧 Testing Model Parameters Endpoint...")
    
    try:
        response = requests.get(f"{BASE_URL}/ml/parameters/", headers=HEADERS)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Model parameters retrieved successfully")
            print(f"   Total parameters: {data.get('total_parameters', 0)}")
            print(f"   Scenario suggestions: {len(data.get('scenario_suggestions', {}))}")
            
            # Show available parameters
            parameters = data.get('parameters', {})
            print(f"   Available parameters:")
            for param, info in list(parameters.items())[:3]:  # Show first 3
                print(f"     - {info.get('name', param)}: {info.get('description', 'No description')}")
                
        else:
            print(f"❌ Failed to get model parameters: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"❌ Error getting model parameters: {e}")

if __name__ == "__main__":
    print("🚀 Starting Scenario Storage System Tests")
    print("Make sure the Django server is running on http://localhost:8000")
    print()
    
    try:
        # Test model parameters first
        test_model_parameters()
        
        # Test main CRUD operations
        test_scenario_crud()
        
        print("\n✨ All tests completed!")
        
    except KeyboardInterrupt:
        print("\n⏹️ Tests interrupted by user")
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}")
