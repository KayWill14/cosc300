# Menilinks BI Platform - Chatbot Implementation

## Overview

The Menilinks BI Platform includes a comprehensive chatbot system that provides natural language access to business intelligence data, forecasts, and scenario analysis. The chatbot is designed to **never hallucinate** and only uses actual data from the backend APIs and stored model outputs.

## Key Features

- **Intent Detection**: Automatically detects user intent (KPI lookup, forecasting, what-if scenarios, anomaly explanations)
- **Data Sourcing**: Every response includes exact API endpoints and data sources used
- **Model Integration**: Calls deployed Random Forest models for predictions with confidence scores
- **Audit Logging**: Complete audit trail of all interactions for compliance
- **RBAC Support**: Role-based access control for different user permissions
- **Real-time Processing**: Fast response times with processing time tracking

## Architecture

### Backend Components

1. **Chatbot Service** (`chatbot/services.py`)
   - Intent detection using regex patterns
   - API orchestration and data retrieval
   - Response generation with templates
   - Audit logging

2. **API Endpoints**
   - `/api/v1/chatbot/chat/` - Main chat endpoint
   - `/api/v1/analytics/kpi/` - KPI data retrieval
   - `/api/v1/analytics/anomalies/` - Anomaly detection results
   - `/api/v1/ml/forecast-sales/` - Sales forecasting
   - `/api/v1/ml/predict-duration/` - Project duration prediction
   - `/api/v1/ml/whatif/` - What-if scenario analysis

3. **Database Models**
   - `ChatAudit` - Complete audit trail
   - `ChatSession` - Session management
   - `ChatMessage` - Message history

### Frontend Components

1. **BIChat Component** (`frontend/src/components/BIChat/`)
   - React-based chat interface
   - Real-time message display
   - Scenario form for what-if analysis
   - Drill-down modal for detailed data exploration

## API Contracts

### Main Chat Endpoint

**POST** `/api/v1/chatbot/chat/`

**Request Body:**
```json
{
  "user_id": "string",
  "session_id": "string", 
  "message": "string"
}
```

**Response:**
```json
{
  "reply": "string",
  "sources": ["string"],
  "actions": ["string"],
  "model_version": "string",
  "confidence": 0.87,
  "intent": "kpi_lookup",
  "processing_time": 0.5
}
```

### KPI Lookup Endpoint

**GET** `/api/v1/analytics/kpi/?name=KPI_NAME&period=YYYY-MM`

**Response:**
```json
{
  "kpi": "Net_Profit",
  "period": "2024-03",
  "value": 1234567.89,
  "history": [...],
  "unit": "ZAR",
  "trend": "increasing"
}
```

### Sales Forecast Endpoint

**POST** `/api/v1/ml/forecast-sales/`

**Request Body:**
```json
{
  "horizon_months": 3,
  "region": "East",
  "features": {}
}
```

**Response:**
```json
{
  "forecast": [400000, 420000, 410000],
  "model_version": "v1.2",
  "confidence": 0.87,
  "region": "East",
  "horizon_months": 3
}
```

### What-If Scenario Endpoint

**POST** `/api/v1/ml/whatif/`

**Request Body:**
```json
{
  "changes": {
    "Labor_Expense_pct": 10,
    "Sale_Price_pct": -5
  },
  "target": "Net_Profit"
}
```

**Response:**
```json
{
  "baseline": {"value": 1000000, "unit": "ZAR"},
  "scenario": {"value": 1100000, "unit": "ZAR"},
  "delta": {"value": 100000, "percentage": 10.0, "unit": "ZAR"},
  "model_version": "v1.2",
  "confidence": 0.78,
  "target": "Net_Profit"
}
```

### Anomaly Detection Endpoint

**GET** `/api/v1/analytics/anomalies/?min_score=0.7`

**Response:**
```json
[
  {
    "record_id": "S1-1005",
    "score": 0.92,
    "explanation": "Revenue residual high",
    "top_features": {"Sale_Price": 0.45, "Quantity": 0.32}
  }
]
```

## Authentication & Security

### Authentication Headers

All API calls require authentication:

```javascript
headers: {
  'Content-Type': 'application/json',
  'Authorization': `Bearer ${token}`,
}
```

### RBAC (Role-Based Access Control)

- **Operators**: Limited access to operational KPIs
- **FinancialManagers**: Full access to financial data and forecasts
- **Administrators**: Complete system access

### Audit Logging

Every interaction is logged in the `ChatAudit` table with:
- User ID and role
- Session ID
- Query and response text
- Model version and confidence
- Data sources used
- Processing time
- IP address and user agent

## Usage Examples

### KPI Queries

```
User: "What is our net profit for March 2024?"
Bot: "The Net_Profit for March 2024 was ZAR 1,234,567.89."
```

### Forecasting

```
User: "What is the 3-month sales forecast?"
Bot: "Forecast for the next 3 months: M1: ZAR 400,000, M2: ZAR 420,000, M3: ZAR 410,000. Model v1.2, confidence 87%."
```

### What-If Scenarios

```
User: "What if we increase labor cost by 10%?"
Bot: "Scenario analysis: Baseline: ZAR 1,000,000, Scenario: ZAR 1,100,000, Change: +10.0%. Model v1.2, confidence 78%."
```

### Anomaly Explanations

```
User: "Explain the recent cost anomalies"
Bot: "Anomaly explanation: Revenue residual high. Score: 0.92, Top features: Sale_Price(0.45), Quantity(0.32)."
```

## Frontend Integration

### Using the BIChat Component

```jsx
import BIChat from './components/BIChat';

function App() {
  const [showChat, setShowChat] = useState(false);
  
  return (
    <div>
      <button onClick={() => setShowChat(true)}>
        Open BI Assistant
      </button>
      
      {showChat && (
        <BIChat 
          user={currentUser} 
          onClose={() => setShowChat(false)} 
        />
      )}
    </div>
  );
}
```

### Component Features

- **Real-time messaging** with auto-scroll
- **Confidence indicators** with color coding
- **Source attribution** for all data
- **Scenario builder** for what-if analysis
- **Drill-down modal** for detailed exploration
- **Responsive design** for mobile devices

## Model Integration

### Random Forest Models

The chatbot integrates with pre-trained Random Forest models:

1. **Sales Forecasting Model** (v1.2)
   - Predicts monthly sales based on historical data
   - Includes regional variations and seasonal patterns
   - Confidence scoring based on data quality

2. **Project Duration Model** (v1.0)
   - Predicts project completion time
   - Considers task type, load count, and material status
   - Provides risk assessment and recommendations

3. **What-If Scenario Model** (v1.2)
   - Simulates impact of business changes
   - Supports multiple variable adjustments
   - Calculates confidence based on change magnitude

### Model Confidence Handling

- **High Confidence (≥80%)**: Standard response
- **Medium Confidence (60-79%)**: Include confidence warning
- **Low Confidence (<60%)**: Recommend manual review

## Error Handling

### No Data Available

When requested data is not available:
```
"I don't have that data. Please upload or query the dataset."
```

### API Errors

Graceful handling of API failures with fallback responses and error logging.

### Model Failures

Automatic fallback to statistical predictions when ML models are unavailable.

## Performance & Scalability

### Response Times

- **Intent Detection**: <50ms
- **API Calls**: <200ms per endpoint
- **Total Response**: <500ms average

### Caching

- Session-based caching for repeated queries
- Model prediction caching for similar inputs

### Rate Limiting

- 60 requests per minute per user
- Configurable limits per role

## Monitoring & Analytics

### Chatbot Analytics

Track usage patterns and performance:
- Most common intents
- Success rates by intent
- Average response times
- User satisfaction scores

### Audit Reports

Generate compliance reports from audit logs:
- User activity summaries
- Data access patterns
- Model usage statistics

## Configuration

### Environment Variables

```bash
# API Configuration
API_BASE_URL=http://localhost:8000/api/v1

# Model Configuration
MODEL_PATH=/path/to/models
CONFIDENCE_THRESHOLD=0.6

# Security Configuration
ENABLE_RATE_LIMITING=true
RATE_LIMIT_PER_MINUTE=60

# Audit Configuration
AUDIT_RETENTION_DAYS=365
```

### Disabling/Throttling

To disable or throttle the chatbot for high load:

1. **Temporary Disable**:
   ```python
   # In settings.py
   CHATBOT_ENABLED = False
   ```

2. **Throttle Requests**:
   ```python
   # Adjust rate limits
   RATE_LIMIT_PER_MINUTE = 10
   ```

3. **Reduce Model Complexity**:
   ```python
   # Use simpler intent detection
   USE_SIMPLE_INTENT_DETECTION = True
   ```

## Testing

### Unit Tests

Run the test suite:
```bash
python manage.py test chatbot.tests
```

### Integration Tests

Test API endpoints:
```bash
python manage.py test chatbot.tests.ChatViewTests
```

### Frontend Tests

Test React components:
```bash
npm test -- --testPathPattern=BIChat
```

## Deployment

### Backend Deployment

1. Run migrations:
   ```bash
   python manage.py makemigrations chatbot
   python manage.py migrate
   ```

2. Load initial data:
   ```bash
   python manage.py loaddata chatbot_fixtures
   ```

3. Start services:
   ```bash
   python manage.py runserver
   ```

### Frontend Deployment

1. Build the application:
   ```bash
   npm run build
   ```

2. Deploy to web server or CDN

## Support & Maintenance

### Logs

Monitor chatbot performance:
- `logs/chatbot.log` - General chatbot logs
- `logs/audit.log` - Audit trail logs
- `logs/error.log` - Error logs

### Health Checks

Check system health:
```bash
curl -X GET /api/v1/chatbot/health/
```

### Updates

Regular updates include:
- Model retraining with new data
- Intent pattern improvements
- Response template updates
- Security patches

## Compliance & Security

### Data Privacy

- No personally identifiable information in responses
- Audit logs exclude sensitive data
- Session data not persisted beyond audit requirements

### Access Control

- Authentication required for all endpoints
- Role-based permissions enforced
- IP-based access restrictions available

### Audit Compliance

- Complete audit trail maintained
- Configurable retention periods
- Export capabilities for compliance reports

---

For technical support or questions, contact the development team or refer to the API documentation at `/api/docs/`.
