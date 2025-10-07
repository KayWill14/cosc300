# Customer Churn Prediction Integration - Menilinks BI Platform

## Overview

This document describes the integration of the Customer Churn / Volume-Reduction prediction module with the Menilinks BI Platform. The integration provides a comprehensive solution for predicting customer churn and generating actionable retention recommendations.

## 🎯 Purpose

The churn prediction module serves the following purposes:

1. **Predict Customer Churn**: Identify customers likely to reduce volumes or stop buying in the next period
2. **Generate Retention Recommendations**: Produce actionable, prioritized retention strategies for at-risk customers
3. **Monitor Risk Levels**: Track customer risk segments and alert on high-risk customers
4. **Track Retention Actions**: Manage and monitor the effectiveness of retention strategies

## 🏗️ Architecture

### Backend Integration

#### Django App Structure
```
backend/churn_prediction/
├── models.py              # Database models for predictions, alerts, actions
├── views.py               # API endpoints and business logic
├── serializers.py         # Django REST Framework serializers
├── urls.py                # URL routing
├── admin.py               # Django admin interface
├── churn_service.py       # Core churn prediction logic
├── train_churn_model.py   # Model training functionality
└── management/commands/   # Django management commands
```

#### Database Models

1. **ChurnPrediction**: Stores customer churn predictions and risk assessments
2. **ChurnModelMetrics**: Tracks model performance and training history
3. **CustomerRetentionAction**: Manages retention strategies and their outcomes
4. **ChurnAlert**: Handles alerts for high-risk customers

#### API Endpoints

- `POST /api/v1/churn/predict/` - Predict churn for specific customers
- `POST /api/v1/churn/predict-batch/` - Batch prediction from CSV upload
- `GET /api/v1/churn/dashboard/` - Dashboard data and metrics
- `POST /api/v1/churn/retrain/` - Retrain the prediction model
- `GET /api/v1/churn/metrics/` - Model performance metrics
- `GET /api/v1/churn/health/` - Service health check

### Frontend Integration

#### React Components Structure
```
frontend/src/components/ChurnPrediction/
├── ChurnPrediction.js        # Main component with tab navigation
├── ChurnDashboard.js         # Dashboard with metrics and charts
├── ChurnPredictionsList.js   # Predictions list with filtering
├── ChurnAlerts.js           # Alerts management
├── RetentionActions.js      # Retention strategies management
├── ModelManagement.js       # Model training and monitoring
└── index.js                 # Component exports
```

#### Features

1. **Dashboard**: Key metrics, risk distribution, recent predictions
2. **Predictions Management**: View, filter, and create new predictions
3. **Alerts System**: Monitor and manage high-risk customer alerts
4. **Retention Actions**: Plan and track customer retention strategies
5. **Model Management**: Monitor model performance and retrain

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8+
- Django 4.0+
- React 18+
- Required Python packages: `imbalanced-learn`, `shap`, `xgboost`

### Backend Setup

1. **Install Dependencies**:
```bash
cd backend
source bivenv/bin/activate
pip install imbalanced-learn shap xgboost
```

2. **Run Migrations**:
```bash
python manage.py makemigrations churn_prediction
python manage.py migrate
```

3. **Copy Model Files**:
```bash
cp ../PredictCustomer/churn_model.joblib churn_prediction/
cp ../PredictCustomer/scaler.joblib churn_prediction/
cp ../PredictCustomer/churn_features.json churn_prediction/
```

4. **Test Integration**:
```bash
python manage.py test_churn_prediction
```

### Frontend Setup

1. **Install Dependencies** (if not already installed):
```bash
cd frontend
npm install
```

2. **Start Development Server**:
```bash
npm start
```

## 📊 Usage

### Accessing the Module

1. Navigate to the BI Platform
2. Click on "Churn Prediction" in the sidebar
3. The module provides 5 main tabs:
   - **Dashboard**: Overview and key metrics
   - **Predictions**: Manage customer predictions
   - **Alerts**: Monitor high-risk customers
   - **Retention Actions**: Plan retention strategies
   - **Model Management**: Monitor and retrain the model

### Making Predictions

#### Individual Predictions
1. Go to the "Predictions" tab
2. Click "Predict Churn"
3. Enter customer IDs (one per line)
4. Click "Predict Churn for X Customers"

#### Batch Predictions
1. Go to the "Predictions" tab
2. Click "Batch Upload"
3. Upload a CSV file with customer data
4. The system will process all customers in the file

### Managing Alerts

1. Go to the "Alerts" tab
2. View unread and unresolved alerts
3. Mark alerts as read or resolved
4. Filter by severity level

### Creating Retention Actions

1. Go to the "Retention Actions" tab
2. Click "New Action"
3. Fill in the action details:
   - Customer ID
   - Action type (contact, discount, service, etc.)
   - Description
   - Cost and expected impact
   - Planned date
4. Click "Create Action"

### Model Management

1. Go to the "Model Management" tab
2. View current model performance metrics
3. Monitor training history
4. Retrain the model with new data

## 🔧 Configuration

### Model Configuration

The churn prediction model can be configured through the `ChurnConfig` class:

```python
from churn_prediction.churn_service import ChurnConfig

config = ChurnConfig(
    feature_window_days=90,        # Historical data window
    prediction_window_days=30,     # Future prediction window
    churn_volume_threshold=0.5,    # Volume reduction threshold
    high_risk_threshold=0.7,       # High risk probability threshold
    medium_risk_threshold=0.4,     # Medium risk probability threshold
    random_state=42
)
```

### Business Rules

The system implements the following business rules:

- **High Risk**: Churn probability > 70%
- **Medium Risk**: Churn probability 40-70%
- **Low Risk**: Churn probability < 40%
- **Critical Risk**: Churn probability > 85%

### Alert Thresholds

- **Critical**: Churn probability > 85%
- **High**: Churn probability > 70%
- **Medium**: Churn probability > 50%
- **Low**: Churn probability > 30%

## 📈 Features

### Advanced Analytics

1. **Risk Segmentation**: Automatic customer risk classification
2. **Feature Importance**: SHAP-based feature contribution analysis
3. **Volume Prediction**: Predict future volume changes
4. **Revenue Impact**: Calculate potential revenue at risk
5. **ROI Analysis**: Estimate retention strategy effectiveness

### Business Intelligence

1. **Dashboard Metrics**: Key performance indicators
2. **Trend Analysis**: Historical prediction accuracy
3. **Risk Distribution**: Customer risk level breakdown
4. **Action Tracking**: Retention strategy outcomes
5. **Model Performance**: AUC, precision, recall, F1 scores

### Automation

1. **Automatic Alerts**: Generate alerts for high-risk customers
2. **Batch Processing**: Process multiple customers simultaneously
3. **Model Retraining**: Automated model performance monitoring
4. **Recommendation Engine**: AI-powered retention suggestions

## 🔍 API Reference

### Predict Churn
```http
POST /api/v1/churn/predict/
Content-Type: application/json

{
    "customer_ids": ["Customer1", "Customer2"],
    "as_of_date": "2024-12-01",
    "include_recommendations": true
}
```

### Get Dashboard Data
```http
GET /api/v1/churn/dashboard/
```

### Retrain Model
```http
POST /api/v1/churn/retrain/
Content-Type: application/json

{
    "data_path": "path/to/data.csv",
    "model_version": "churn_rf_v1.2",
    "config_overrides": {}
}
```

## 🧪 Testing

### Backend Testing
```bash
# Test the integration
python manage.py test_churn_prediction

# Test with specific customers
python manage.py test_churn_prediction --customer-ids CustomerA CustomerB CustomerC
```

### Frontend Testing
1. Navigate to `/churn-prediction`
2. Test each tab functionality
3. Verify API calls work correctly
4. Check responsive design on different screen sizes

## 📊 Data Format

### Input Data Format
The system expects CSV data with the following columns:
- `Sale_Date`: Date of sale (YYYY-MM-DD)
- `Customer`: Customer identifier
- `Material_Status`: Type of material
- `Quantity_KG`: Quantity in kilograms
- `Sale_Price_per_KG`: Sale price per kilogram
- `Cost_Price_per_KG`: Cost price per kilogram
- `Revenue`: Total revenue
- `Direct_Cost`: Direct costs
- `Gross_Profit`: Gross profit
- Additional expense columns...

### Output Data Format
Predictions include:
- Customer ID and name
- Churn probability
- Risk segment
- Predicted volume change
- Top risk factors
- Retention recommendations
- Revenue impact estimates

## 🔒 Security

### Authentication
- All API endpoints require authentication
- JWT token-based authentication
- Role-based access control

### Data Protection
- Customer data encryption
- Secure API communication
- Audit logging for all actions

## 🚨 Troubleshooting

### Common Issues

1. **Model Loading Failed**
   - Ensure model files are in the correct location
   - Check file permissions
   - Verify model file integrity

2. **API Errors**
   - Check authentication token
   - Verify API endpoint URLs
   - Check server logs for detailed errors

3. **Frontend Issues**
   - Clear browser cache
   - Check console for JavaScript errors
   - Verify API server is running

### Debug Mode

Enable debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📚 Documentation

- [API Documentation](http://localhost:8000/api/docs/)
- [Model Architecture](docs/model_architecture.md)
- [Business Rules](docs/business_rules.md)
- [Deployment Guide](docs/deployment.md)

## 🤝 Contributing

1. Follow the existing code style
2. Add tests for new functionality
3. Update documentation
4. Submit pull requests

## 📞 Support

For support and questions:
- Email: support@menilinks.com
- Documentation: [docs.menilinks.com](https://docs.menilinks.com)
- Issues: [GitHub Issues](https://github.com/menilinks/bi-platform/issues)

## 🔄 Version History

- **v1.0.0**: Initial integration with basic functionality
- **v1.1.0**: Added comprehensive dashboard and analytics
- **v1.2.0**: Enhanced retention action management
- **v1.3.0**: Added model management and retraining capabilities

---

**Note**: This integration is specifically designed for Menilinks Mining Pty's business context. Adjust thresholds and business rules according to your specific requirements.











