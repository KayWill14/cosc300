#!/usr/bin/env python3
"""
Mock API server to test dashboard with real data structure
This simulates the backend API with data that matches the database
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import random
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend testing

# Load the sample data
with open('sample_dashboard_data.json', 'r') as f:
    dashboard_data = json.load(f)

@app.route('/api/v1/dashboard/kpis/', methods=['GET'])
def get_kpis():
    """Get KPIs for the dashboard"""
    return jsonify(dashboard_data)

@app.route('/api/v1/dashboard/widgets/', methods=['GET'])
def get_widgets():
    """Get widgets for the dashboard"""
    widgets = [
        {
            'id': 1,
            'title': 'Revenue Chart',
            'type': 'line',
            'data': dashboard_data['revenueTrend'],
            'config': {
                'xAxis': 'date',
                'yAxis': 'value',
                'color': '#3B82F6'
            }
        },
        {
            'id': 2,
            'title': 'Production Overview',
            'type': 'bar',
            'data': dashboard_data['productionData'],
            'config': {
                'xAxis': 'category',
                'yAxis': 'value',
                'colors': ['#10B981', '#F59E0B', '#EF4444']
            }
        },
        {
            'id': 3,
            'title': 'Cost Breakdown',
            'type': 'pie',
            'data': dashboard_data['costBreakdown'],
            'config': {
                'colors': ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6']
            }
        }
    ]
    return jsonify(widgets)

@app.route('/api/v1/ml/project-prediction/', methods=['POST'])
def project_prediction():
    """Predict project cost and duration using ML model"""
    try:
        data = request.get_json()
        
        # Extract parameters
        project_type = data.get('projectType', 'chrome_processing')
        team_size = data.get('teamSize', 15)
        complexity = data.get('complexity', 'medium')
        start_date = data.get('startDate', datetime.now().strftime('%Y-%m-%d'))
        
        # Map project types to task types
        task_type_mapping = {
            'chrome_processing': 'Loading',
            'equipment_maintenance': 'Crushing',
            'facility_expansion': 'Transport',
            'quality_improvement': 'Quality Testing'
        }
        
        # Map complexity to material status
        material_mapping = {
            'low': 'Crushed',
            'medium': 'Uncrushed',
            'high': 'Tailings'
        }
        
        task_type = task_type_mapping.get(project_type, 'Loading')
        material_status = material_mapping.get(complexity, 'Uncrushed')
        
        # Generate predictions based on historical data patterns
        duration, cost = generate_predictions(task_type, team_size, material_status)
        
        # Calculate confidence scores
        duration_confidence = calculate_confidence(duration, task_type, 'duration')
        cost_confidence = calculate_confidence(cost, task_type, 'cost')
        
        # Calculate success probability
        success_probability = calculate_success_probability(task_type, material_status, team_size)
        
        # Generate risks and recommendations
        risks = generate_risks(task_type, material_status, team_size, duration, cost)
        recommendations = generate_recommendations(task_type, material_status, team_size, duration, cost)
        
        # Get historical statistics
        historical_stats = get_historical_stats(task_type, material_status)
        
        response_data = {
            'predictedDuration': round(duration, 1),
            'predictedCost': round(cost, 2),
            'durationConfidence': duration_confidence,
            'costConfidence': cost_confidence,
            'successProbability': success_probability,
            'risks': risks,
            'recommendations': recommendations,
            'inputParameters': {
                'taskType': task_type,
                'loadCount': team_size,
                'materialStatus': material_status,
                'startDate': start_date
            },
            'historicalStats': historical_stats
        }
        
        return jsonify(response_data)
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Failed to generate predictions'
        }), 500

def generate_predictions(task_type, team_size, material_status):
    """Generate predictions based on historical patterns"""
    
    # Base durations by task type
    base_durations = {
        'Loading': 8,
        'Transport': 6,
        'Washing': 5,
        'Crushing': 10,
        'Weighing': 4,
        'Quality Testing': 7
    }
    
    # Base costs by task type (per load)
    base_costs = {
        'Loading': 5000,
        'Transport': 8000,
        'Washing': 3000,
        'Crushing': 10000,
        'Weighing': 2000,
        'Quality Testing': 5000
    }
    
    # Material multipliers
    material_multipliers = {
        'Crushed': 1.0,
        'Uncrushed': 1.3,
        'Tailings': 1.6
    }
    
    # Calculate base predictions
    base_duration = base_durations.get(task_type, 8)
    base_cost_per_load = base_costs.get(task_type, 5000)
    
    # Adjust for team size
    duration = base_duration * (team_size / 10)  # Normalize to 10 people
    cost = base_cost_per_load * team_size
    
    # Apply material multiplier
    material_mult = material_multipliers.get(material_status, 1.0)
    duration *= material_mult
    cost *= material_mult
    
    # Add some realistic variation
    duration += random.uniform(-1, 2)
    cost += random.uniform(-5000, 10000)
    
    return max(1, duration), max(10000, cost)

def calculate_confidence(value, task_type, metric_type):
    """Calculate confidence score based on historical patterns"""
    base_confidence = 80
    
    # Adjust based on task type
    task_confidence_adjustments = {
        'Loading': 5,
        'Transport': 0,
        'Washing': 10,
        'Crushing': -5,
        'Weighing': 15,
        'Quality Testing': 5
    }
    
    # Adjust based on metric type
    metric_adjustments = {
        'duration': 0,
        'cost': -5
    }
    
    confidence = base_confidence + task_confidence_adjustments.get(task_type, 0) + metric_adjustments.get(metric_type, 0)
    
    # Add some randomness
    confidence += random.uniform(-5, 5)
    
    return max(60, min(95, round(confidence, 1)))

def calculate_success_probability(task_type, material_status, team_size):
    """Calculate success probability based on project parameters"""
    base_probability = 85
    
    # Adjust based on task type
    task_adjustments = {
        'Loading': 5,
        'Transport': 0,
        'Washing': 10,
        'Crushing': -10,
        'Weighing': 15,
        'Quality Testing': 5
    }
    
    # Adjust based on material status
    material_adjustments = {
        'Crushed': 5,
        'Uncrushed': 0,
        'Tailings': -10
    }
    
    # Adjust based on team size
    size_adjustment = 0
    if team_size > 20:
        size_adjustment = -5
    elif team_size < 5:
        size_adjustment = 5
    
    probability = base_probability + task_adjustments.get(task_type, 0) + material_adjustments.get(material_status, 0) + size_adjustment
    
    return max(60, min(95, round(probability, 1)))

def generate_risks(task_type, material_status, team_size, duration, cost):
    """Generate risk analysis"""
    risks = []
    
    # Duration risks
    if duration > 15:
        risks.append({
            'factor': 'Extended Duration',
            'description': 'Project duration exceeds typical timeline',
            'severity': 'medium'
        })
    
    # Cost risks
    if cost > 150000:
        risks.append({
            'factor': 'High Cost',
            'description': 'Project cost is significantly above average',
            'severity': 'high'
        })
    
    # Team size risks
    if team_size > 20:
        risks.append({
            'factor': 'Large Team',
            'description': 'Large team size may impact coordination',
            'severity': 'medium'
        })
    
    # Material risks
    if material_status == 'Tailings':
        risks.append({
            'factor': 'Complex Material',
            'description': 'Tailings processing requires special handling',
            'severity': 'high'
        })
    
    # Task-specific risks
    if task_type == 'Crushing':
        risks.append({
            'factor': 'Equipment Wear',
            'description': 'Crushing operations cause significant equipment wear',
            'severity': 'medium'
        })
    
    return risks

def generate_recommendations(task_type, material_status, team_size, duration, cost):
    """Generate recommendations"""
    recommendations = []
    
    # Duration recommendations
    if duration > 15:
        recommendations.append({
            'title': 'Consider Breaking Down Project',
            'description': 'Split the project into smaller phases to reduce risk',
            'impact': 'Reduce duration by 20-30%'
        })
    
    # Cost recommendations
    if cost > 150000:
        recommendations.append({
            'title': 'Optimize Resource Allocation',
            'description': 'Review resource allocation to reduce costs',
            'impact': 'Potential 15-25% cost reduction'
        })
    
    # Team size recommendations
    if team_size > 15:
        recommendations.append({
            'title': 'Implement Batch Processing',
            'description': 'Process loads in batches to improve efficiency',
            'impact': 'Improve efficiency by 10-15%'
        })
    
    # Material recommendations
    if material_status == 'Tailings':
        recommendations.append({
            'title': 'Enhanced Safety Protocols',
            'description': 'Implement additional safety measures for tailings processing',
            'impact': 'Reduce safety incidents'
        })
    
    # General recommendations
    recommendations.append({
        'title': 'Regular Progress Monitoring',
        'description': 'Set up weekly progress reviews to track project status',
        'impact': 'Early identification of issues'
    })
    
    return recommendations

def get_historical_stats(task_type, material_status):
    """Get historical statistics"""
    # Mock historical data based on task type
    stats_by_task = {
        'Loading': {
            'total_projects': 25,
            'avg_duration': 8.5,
            'avg_cost': 45000,
            'avg_load_count': 12
        },
        'Transport': {
            'total_projects': 20,
            'avg_duration': 6.2,
            'avg_cost': 65000,
            'avg_load_count': 10
        },
        'Washing': {
            'total_projects': 15,
            'avg_duration': 5.8,
            'avg_cost': 35000,
            'avg_load_count': 8
        },
        'Crushing': {
            'total_projects': 18,
            'avg_duration': 11.5,
            'avg_cost': 95000,
            'avg_load_count': 14
        },
        'Weighing': {
            'total_projects': 22,
            'avg_duration': 4.2,
            'avg_cost': 28000,
            'avg_load_count': 6
        },
        'Quality Testing': {
            'total_projects': 16,
            'avg_duration': 7.1,
            'avg_cost': 52000,
            'avg_load_count': 9
        }
    }
    
    return stats_by_task.get(task_type, {
        'total_projects': 20,
        'avg_duration': 7.5,
        'avg_cost': 50000,
        'avg_load_count': 10
    })

@app.route('/api/v1/dashboard/dashboards/', methods=['GET'])
def get_dashboards():
    """Get available dashboards"""
    dashboards = [
        {
            'id': 1,
            'name': 'Main Dashboard',
            'description': 'Overview of key business metrics',
            'isDefault': True,
            'widgets': [1, 2, 3]
        },
        {
            'id': 2,
            'name': 'Operations Dashboard',
            'description': 'Production and operational metrics',
            'isDefault': False,
            'widgets': [2, 3]
        },
        {
            'id': 3,
            'name': 'Financial Dashboard',
            'description': 'Revenue, costs, and profitability',
            'isDefault': False,
            'widgets': [1, 3]
        }
    ]
    return jsonify(dashboards)

@app.route('/health/', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Mock API server is running'})

if __name__ == '__main__':
    print("🚀 Starting Mock API Server...")
    print("📊 Serving real dashboard data structure")
    print("🤖 Project Prediction ML endpoint available")
    print("🌐 API available at: http://localhost:8001")
    print("📋 Endpoints:")
    print("   • GET /api/v1/dashboard/kpis/")
    print("   • GET /api/v1/dashboard/widgets/")
    print("   • POST /api/v1/ml/project-prediction/")
    print("   • GET /api/v1/dashboard/dashboards/")
    print("   • GET /health/")
    print("\n✅ Currency: South African Rands (R)")
    print("✅ No Duplicate Metrics")
    print("✅ Real Data Structure from Database")
    print("✅ ML Project Prediction Integration")
    print("\nPress Ctrl+C to stop the server")
    
    app.run(host='0.0.0.0', port=8001, debug=True) 