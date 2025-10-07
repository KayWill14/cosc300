# Enhanced Natural Language Query (NLQ) & Auto-Report Generator

## Overview

The Enhanced Natural Language Query (NLQ) & Auto-Report Generator is a comprehensive system that allows users to interact with business intelligence data using natural language queries. The system converts plain-English questions into structured queries, generates visualizations, and creates downloadable reports while ensuring data integrity and preventing hallucination.

## Key Features

### 🎯 **Natural Language Processing**
- Converts plain-English questions into structured queries
- Supports complex queries including time-series, comparisons, aggregations, and filters
- High-confidence intent detection with fallback to legacy systems

### 📊 **Advanced Visualizations**
- Interactive charts (line, bar, pie, scatter, area, histogram)
- Data tables with sorting and pagination
- Multi-page PDF reports with executive summaries

### 🔒 **Data Integrity & Security**
- **No Hallucination**: All responses based only on actual data
- Deterministic query building with parameterized SQL/ORM queries
- Comprehensive audit logging for compliance
- Data validation against documented schema

### 📈 **Auto-Report Generation**
- Multi-section PDF reports with KPIs, trends, and analysis
- Downloadable in PDF, CSV, and HTML formats
- Customizable report sections and layouts

## Architecture

### Backend Components

#### 1. NLQ Parser (`nlq_parser.py`)
- **Purpose**: Converts natural language queries into structured parameters
- **Key Classes**:
  - `NLQParser`: Main parser with intent detection and entity extraction
  - `ParsedQuery`: Structured representation of parsed queries
  - `QueryType`: Enum for supported query types
  - `TimeRange`, `MetricSpec`, `FilterSpec`: Data structures for query components

#### 2. Query Builder (`query_builder.py`)
- **Purpose**: Maps parsed intents to parameterized SQL/ORM queries
- **Key Features**:
  - Deterministic query generation (no raw SQL concatenation)
  - Support for Django ORM with proper parameterization
  - Time-based filtering and aggregation
  - Error handling and validation

#### 3. Visualization Engine (`visualization_engine.py`)
- **Purpose**: Generates charts, tables, and downloadable reports
- **Key Classes**:
  - `VisualizationEngine`: Main engine for generating visualizations
  - `ChartConfig`, `TableConfig`, `ReportConfig`: Configuration classes
  - Support for matplotlib, seaborn, and Chart.js integration

#### 4. Enhanced Chatbot Service (`services.py`)
- **Purpose**: Orchestrates the complete NLQ workflow
- **Key Features**:
  - Integration of all NLQ components
  - Fallback to legacy intent detection
  - Enhanced audit logging
  - Response generation with visualizations

### Frontend Components

#### Enhanced BI Chat Component (`EnhancedBIChat.jsx`)
- **Purpose**: React-based interface for NLQ interactions
- **Key Features**:
  - Real-time chat interface with message history
  - Interactive chart display using Chart.js
  - Table rendering with sorting and pagination
  - Report download functionality
  - Help system with query examples

## Supported Query Types

### 1. KPI Lookup
**Examples:**
- "What is our net profit for March 2024?"
- "Show me the revenue for last quarter"
- "What was our total expense this year?"

**Features:**
- Direct metric queries
- Time period filtering
- Aggregation support (sum, average, count, etc.)

### 2. Time Series Analysis
**Examples:**
- "Show monthly revenue trend for 2024"
- "Display quarterly profit over the last 2 years"
- "Chart the daily sales for this month"

**Features:**
- Automatic time grouping (daily, weekly, monthly, quarterly, yearly)
- Interactive line charts
- Trend analysis and insights

### 3. Comparison Queries
**Examples:**
- "Compare revenue vs cost for East and West regions"
- "Show profit comparison between last quarter and this quarter"
- "Compare customer count by region"

**Features:**
- Multi-metric comparisons
- Regional and categorical comparisons
- Bar charts for visual comparison

### 4. Aggregation & Grouping
**Examples:**
- "Top 5 customers by revenue this year"
- "Show highest expense categories"
- "List the best performing regions"

**Features:**
- Top/bottom N queries
- Group by functionality
- Sortable data tables

### 5. Filtered Queries
**Examples:**
- "Sales for ChromeX in North region between Jan and Mar 2025"
- "Revenue for gold mining projects only"
- "Profit for new customers in the last 6 months"

**Features:**
- Multi-dimensional filtering
- Date range filtering
- Product and region filtering

### 6. Report Generation
**Examples:**
- "Generate a PDF report of last quarter: summary KPIs, revenue trend, top 5 customers"
- "Create comprehensive report with executive summary and trend analysis"
- "Download monthly report with KPIs and charts"

**Features:**
- Multi-section reports
- Executive summaries
- KPI dashboards
- Trend analysis
- Downloadable in multiple formats

### 7. Forecasting (Integration)
**Examples:**
- "Forecast revenue next 3 months for East region"
- "Predict profit for the next quarter"
- "What will our sales be next year?"

**Features:**
- Integration with existing ML forecasting models
- Confidence scoring
- Regional forecasting

## API Endpoints

### Enhanced Chat Endpoint
```
POST /api/v1/chatbot/chat/enhanced/
```
**Request:**
```json
{
  "message": "What is our net profit for March 2024?",
  "session_id": "session_123"
}
```

**Response:**
```json
{
  "reply": "The Net Profit for March 2024 was ZAR 1,234,567.89.",
  "confidence": 0.95,
  "query_type": "kpi_lookup",
  "model_version": "2.0",
  "data_available": true,
  "sources": ["KPI data for net_profit"],
  "visualizations": [],
  "tables": [],
  "reports": [],
  "processing_time": 0.45
}
```

### NLQ Parser Endpoint
```
POST /api/v1/chatbot/nlq/parse/
```
**Request:**
```json
{
  "query": "Show monthly revenue trend for 2024"
}
```

**Response:**
```json
{
  "success": true,
  "parsed_query": {
    "query_type": "time_series",
    "metrics": [{"name": "revenue", "aggregation": null}],
    "time_range": {
      "start_date": "2024-01-01T00:00:00",
      "end_date": "2024-12-31T23:59:59"
    },
    "confidence": 0.87
  }
}
```

### Visualization Endpoint
```
POST /api/v1/chatbot/visualization/
```
**Request:**
```json
{
  "type": "chart",
  "chart_type": "line",
  "title": "Revenue Trend",
  "x_axis": "date",
  "y_axis": "value",
  "data": [
    {"date": "2024-01-01", "value": 100000},
    {"date": "2024-02-01", "value": 120000}
  ]
}
```

### Report Download Endpoint
```
POST /api/v1/chatbot/report/download/
```
**Request:**
```json
{
  "report_data": {
    "title": "Q1 2024 Report",
    "sections": [...]
  },
  "format": "pdf"
}
```

## Data Schema & Validation

### Available Metrics
- `revenue`: Total revenue
- `net_profit`: Net profit after expenses
- `total_expense`: Total operational expenses
- `labor_expense`: Labor and salary costs
- `maintenance_expense`: Maintenance and repair costs
- `material_cost`: Material and supply costs
- `quantity`: Product/service quantities
- `sale_price`: Unit sale prices
- `customer_count`: Number of customers
- `project_count`: Number of projects
- `completion_rate`: Project completion rates
- `duration`: Project durations

### Available Filters
- `region`: Geographic regions (North, South, East, West)
- `product`: Product types (Chrome, Iron, Coal, Gold, Diamond)
- `customer_type`: Customer categories
- `project_type`: Project categories
- `status`: Project or transaction status

### Time Periods
- `today`, `yesterday`
- `this_week`, `last_week`
- `this_month`, `last_month`
- `this_quarter`, `last_quarter`
- `this_year`, `last_year`
- `ytd` (year to date), `qtd` (quarter to date), `mtd` (month to date)

## Security & Compliance

### Data Integrity
- **No Hallucination Policy**: All responses must be based on actual data
- **Data Validation**: Queries validated against documented schema
- **Error Handling**: Clear error messages when data is not available

### Audit Logging
- Complete audit trail of all interactions
- User ID, session ID, query text, and response
- Model version and confidence scores
- Data sources and processing time
- IP address and user agent tracking

### Access Control
- Role-based access control (RBAC)
- Authentication required for all endpoints
- Session management and timeout
- Rate limiting per user

## Installation & Setup

### Backend Dependencies
```bash
pip install django
pip install djangorestframework
pip install matplotlib
pip install seaborn
pip install pandas
pip install numpy
```

### Frontend Dependencies
```bash
npm install react
npm install @mui/material
npm install @mui/icons-material
npm install chart.js
npm install react-chartjs-2
npm install axios
```

### Database Setup
```bash
python manage.py makemigrations chatbot
python manage.py migrate
```

### Configuration
Update `settings.py`:
```python
# Add to INSTALLED_APPS
'chatbot',

# NLQ Configuration
NLQ_ENABLED = True
NLQ_CONFIDENCE_THRESHOLD = 0.7
NLQ_MAX_QUERY_LENGTH = 500
```

## Usage Examples

### Basic KPI Query
```javascript
const response = await fetch('/api/v1/chatbot/chat/enhanced/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${token}`
  },
  body: JSON.stringify({
    message: "What is our net profit for March 2024?",
    session_id: "session_123"
  })
});

const data = await response.json();
console.log(data.reply); // "The Net Profit for March 2024 was ZAR 1,234,567.89."
```

### Time Series Query with Chart
```javascript
const response = await fetch('/api/v1/chatbot/chat/enhanced/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${token}`
  },
  body: JSON.stringify({
    message: "Show monthly revenue trend for 2024",
    session_id: "session_123"
  })
});

const data = await response.json();
// data.visualizations[0] contains the chart data
```

### Report Generation
```javascript
const response = await fetch('/api/v1/chatbot/chat/enhanced/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${token}`
  },
  body: JSON.stringify({
    message: "Generate a PDF report of last quarter: summary KPIs, revenue trend, top 5 customers",
    session_id: "session_123"
  })
});

const data = await response.json();
// data.reports[0] contains the report data
```

## Testing

### Run Unit Tests
```bash
python manage.py test chatbot.tests.test_nlq_system
```

### Run Integration Tests
```bash
python manage.py test chatbot.tests.test_nlq_system.IntegrationTests
```

### Test Coverage
```bash
coverage run --source='.' manage.py test
coverage report
coverage html
```

## Performance & Scalability

### Response Times
- **Intent Detection**: <50ms
- **Query Parsing**: <100ms
- **Query Building**: <200ms
- **Visualization Generation**: <500ms
- **Total Response**: <1s average

### Caching Strategy
- Session-based caching for repeated queries
- Model prediction caching for similar inputs
- Chart generation caching for identical data

### Rate Limiting
- 60 requests per minute per user
- Configurable limits per role
- Burst protection for high-load scenarios

## Monitoring & Analytics

### Chatbot Analytics
Track usage patterns and performance:
- Most common query types
- Success rates by query type
- Average response times
- User satisfaction scores
- Error rates and types

### Audit Reports
Generate compliance reports from audit logs:
- User activity summaries
- Data access patterns
- Model usage statistics
- Security event tracking

## Troubleshooting

### Common Issues

#### Low Confidence Scores
- **Cause**: Ambiguous or complex queries
- **Solution**: Provide more specific queries or use examples

#### Data Not Available Errors
- **Cause**: Requested data not in the system
- **Solution**: Check available metrics and filters using `/api/v1/chatbot/data/validate/`

#### Visualization Errors
- **Cause**: Invalid chart configuration or data format
- **Solution**: Verify data structure and chart type compatibility

### Debug Mode
Enable debug logging:
```python
LOGGING = {
    'loggers': {
        'chatbot': {
            'level': 'DEBUG',
            'handlers': ['console', 'file']
        }
    }
}
```

## Future Enhancements

### Planned Features
1. **Voice Interface**: Speech-to-text and text-to-speech support
2. **Advanced NLP**: Integration with transformer models for better understanding
3. **Custom Dashboards**: User-defined dashboard creation
4. **Real-time Updates**: WebSocket support for live data updates
5. **Mobile App**: Native mobile application
6. **Multi-language Support**: Support for multiple languages
7. **Advanced Analytics**: Machine learning insights and recommendations

### Performance Improvements
1. **Query Optimization**: Advanced query optimization and indexing
2. **Caching Layer**: Redis-based caching for better performance
3. **Async Processing**: Background processing for complex queries
4. **Load Balancing**: Horizontal scaling support

## Support & Maintenance

### Logs
Monitor system performance:
- `logs/chatbot.log` - General chatbot logs
- `logs/nlq.log` - NLQ parsing logs
- `logs/audit.log` - Audit trail logs
- `logs/error.log` - Error logs

### Health Checks
```bash
curl -X GET /api/v1/chatbot/health/
```

### Updates
Regular updates include:
- Model retraining with new data
- Intent pattern improvements
- Response template updates
- Security patches
- Performance optimizations

---

For technical support or questions, contact the development team or refer to the API documentation at `/api/docs/`.
