#!/usr/bin/env python3
"""
Simple Flask server to test the prediction service
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os

# Add the backend directory to the path
sys.path.append('backend')

# Import the prediction service
from ml_models.prediction_service import ProjectPredictionService

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Create prediction service instance
prediction_service = ProjectPredictionService()

@app.route('/test-prediction', methods=['POST'])
def test_prediction():
    """Test prediction endpoint"""
    try:
        data = request.get_json()
        
        # Extract parameters
        task_type = data.get('projectType', 'Loading')
        load_count = data.get('loadCount', 15)
        material_status = data.get('materialStatus', 'Uncrushed')
        start_date_str = data.get('startDate', '2024-12-01')
        
        # Validate load count
        load_count = max(1, min(load_count, 1000))
        
        # Convert start date
        from datetime import datetime
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
        
        print(f"Flask: Making prediction for {task_type}, {load_count}, {material_status}, {start_date}")
        
        # Make prediction
        duration, cost = prediction_service.predict_project(task_type, load_count, material_status, start_date)
        
        print(f"Flask: Prediction result - duration={duration}, cost={cost}")
        
        # Generate realistic risks and recommendations based on load count and task type
        risks = []
        recommendations = []
        
        # Load count based risks
        if load_count > 500:
            risks.append({
                'factor': 'Project Scale',
                'description': f'Large project with {load_count} loads may require additional resources and planning',
                'severity': 'high'
            })
            recommendations.append({
                'category': 'Resource Planning',
                'suggestion': 'Consider breaking this into multiple phases or adding additional equipment',
                'priority': 'high'
            })
        elif load_count > 100:
            risks.append({
                'factor': 'Project Complexity',
                'description': f'Medium-scale project with {load_count} loads requires careful scheduling',
                'severity': 'medium'
            })
            recommendations.append({
                'category': 'Scheduling',
                'suggestion': 'Plan for optimal weather conditions and ensure adequate staffing',
                'priority': 'medium'
            })
        elif load_count > 50:
            risks.append({
                'factor': 'Resource Allocation',
                'description': f'Project with {load_count} loads requires proper resource planning',
                'severity': 'medium'
            })
            recommendations.append({
                'category': 'Resource Planning',
                'suggestion': 'Ensure equipment availability and crew scheduling',
                'priority': 'medium'
            })
        else:
            risks.append({
                'factor': 'Load Count',
                'description': f'Project involves {load_count} loads which is within normal range',
                'severity': 'low'
            })
            recommendations.append({
                'category': 'Resource Planning',
                'suggestion': 'Consider scheduling during optimal weather conditions for best efficiency',
                'priority': 'medium'
            })
        
        # Task-specific recommendations based on actual data patterns
        if task_type == 'Crushing':
            recommendations.append({
                'category': 'Equipment',
                'suggestion': 'Ensure crushing equipment is properly maintained and calibrated',
                'priority': 'medium'
            })
            if material_status == 'Tailings':
                risks.append({
                    'factor': 'Material Processing',
                    'description': 'Tailings processing requires specialized equipment and safety protocols',
                    'severity': 'medium'
                })
        elif task_type == 'Transport':
            recommendations.append({
                'category': 'Logistics',
                'suggestion': 'Plan transport routes and consider traffic conditions',
                'priority': 'medium'
            })
            if load_count > 15:
                recommendations.append({
                    'category': 'Fleet Management',
                    'suggestion': 'Consider multiple vehicles or trips to optimize delivery schedule',
                    'priority': 'medium'
                })
        elif task_type == 'Quality Testing':
            recommendations.append({
                'category': 'Quality Control',
                'suggestion': 'Ensure testing equipment is calibrated and staff are properly trained',
                'priority': 'high'
            })
            if material_status == 'Uncrushed':
                risks.append({
                    'factor': 'Testing Complexity',
                    'description': 'Uncrushed material may require additional testing procedures',
                    'severity': 'medium'
                })
        elif task_type == 'Washing':
            recommendations.append({
                'category': 'Water Management',
                'suggestion': 'Ensure adequate water supply and proper waste water handling',
                'priority': 'medium'
            })
        elif task_type == 'Weighing':
            recommendations.append({
                'category': 'Equipment Calibration',
                'suggestion': 'Verify weighing equipment accuracy before project start',
                'priority': 'high'
            })
        elif task_type == 'Loading':
            recommendations.append({
                'category': 'Equipment',
                'suggestion': 'Ensure loading equipment is properly sized for the material type',
                'priority': 'medium'
            })
        
        # Material status specific risks
        if material_status == 'Tailings':
            risks.append({
                'factor': 'Material Handling',
                'description': 'Tailings require special handling procedures and safety measures',
                'severity': 'medium'
            })
            recommendations.append({
                'category': 'Safety',
                'suggestion': 'Implement proper safety protocols for tailings handling',
                'priority': 'high'
            })
        elif material_status == 'Uncrushed':
            risks.append({
                'factor': 'Processing Time',
                'description': 'Uncrushed material may require additional processing time',
                'severity': 'low'
            })
        
        # Duration-based recommendations
        if duration > 14:
            recommendations.append({
                'category': 'Project Management',
                'suggestion': 'Consider breaking into phases for better resource management',
                'priority': 'medium'
            })
        elif duration > 7:
            recommendations.append({
                'category': 'Scheduling',
                'suggestion': 'Plan for potential weather delays and equipment maintenance',
                'priority': 'medium'
            })
        
        return jsonify({
            'predictedDuration': round(duration, 1),
            'predictedCost': round(cost, 2),
            'durationConfidence': 85,
            'costConfidence': 80,
            'successProbability': 95.0,
            'risks': risks,
            'recommendations': recommendations,
            'message': 'Prediction completed successfully'
        })
        
    except Exception as e:
        print(f"Flask: Error - {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Starting Flask test server...")
    app.run(host='0.0.0.0', port=8002, debug=True) 