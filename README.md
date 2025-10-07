# Menilinks Mining BI Platform

A comprehensive Business Intelligence web application for Menilinks Mining Pty's chrome wash plant operations, providing interactive dashboards, predictive analytics, and automated reporting.

## 🚀 Features

### Core Functionality
- **Data Ingestion & Validation**: CSV uploads, manual forms, real-time data synchronization
- **Interactive Dashboards**: Role-based dashboards with customizable widgets
- **Predictive Analytics**: Project duration & cost estimation, sales forecasting
- **What-If Analysis**: Scenario planning for cost, price, and operational changes
- **Anomaly Detection**: Automated detection of unusual patterns in data
- **Automated Reporting**: Scheduled report generation and delivery
- **Chatbot Interface**: Conversational AI for querying KPIs and forecasts
- **Alert System**: Real-time monitoring and notification system

### Security & Access Control
- **Multi-Factor Authentication (MFA)**: Enhanced security with TOTP
- **Role-Based Access Control (RBAC)**: Granular permissions by user role
- **Data Encryption**: AES-256 encryption at rest, TLS in transit
- **Audit Logging**: Comprehensive activity tracking

## 🏗️ Architecture

### Technology Stack
- **Frontend**: React.js with Tailwind CSS, Redux for state management
- **Backend**: Django 4.2 + Django REST Framework
- **Database**: PostgreSQL 13
- **ETL Orchestration**: Apache Airflow 2.7
- **Machine Learning**: scikit-learn, XGBoost
- **Authentication**: django-two-factor-auth + PyOTP
- **Containerization**: Docker with Docker Compose
- **Deployment**: Kubernetes ready (with Helm charts)

### System Architecture
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React.js      │    │   Django API    │    │   PostgreSQL    │
│   Frontend      │◄──►│   Backend       │◄──►│   Database      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │              ┌─────────────────┐              │
         │              │   Apache        │              │
         │              │   Airflow       │              │
         │              │   (ETL/ML)      │              │
         │              └─────────────────┘              │
         │                       │                       │
         │              ┌─────────────────┐              │
         │              │   Redis         │              │
         │              │   (Cache/Celery)│              │
         │              └─────────────────┘              │
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                    ┌─────────────────┐
                    │   ML Models     │
                    │   Storage       │
                    └─────────────────┘
```

## 📁 Project Structure

```
menilinks-bi-platform/
├── frontend/                 # React.js frontend application
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── store/          # Redux store
│   │   └── utils/          # Utility functions
│   ├── public/             # Static assets
│   └── package.json        # Frontend dependencies
├── backend/                 # Django backend API
│   ├── accounts/           # User authentication & management
│   ├── analytics/          # KPI monitoring & analytics
│   ├── alerts/             # Alert system
│   ├── chatbot/            # Conversational AI
│   ├── customers/          # Customer management
│   ├── dashboard/          # Dashboard configuration
│   ├── data_ingestion/     # Data upload & validation
│   ├── ml_models/          # Machine learning models
│   ├── projects/           # Project management
│   ├── reporting/          # Report generation
│   ├── sales/              # Sales data management
│   ├── scenarios/          # What-if analysis
│   ├── menilinks_bi/       # Django project settings
│   └── requirements.txt    # Python dependencies
├── airflow/                # Apache Airflow DAGs
│   ├── dags/              # ETL and ML training DAGs
│   ├── logs/              # Airflow logs
│   ├── plugins/           # Custom Airflow plugins
│   └── Dockerfile         # Airflow container
├── ml_models/             # Machine learning models
│   ├── training/          # Model training scripts
│   └── deployment/        # Model deployment configs
├── k8s/                   # Kubernetes manifests
├── docs/                  # Documentation
├── scripts/               # Utility scripts
├── tests/                 # Test suites
├── docker-compose.yml     # Local development setup
└── README.md             # This file
```

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 16+ and npm
- Python 3.9+
- PostgreSQL 13+

### Local Development Setup

1. **Clone the repository**:
```bash
git clone <repository-url>
cd menilinks-bi-platform
```

2. **Start the development environment**:
```bash
docker-compose up -d
```

3. **Access the application**:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/api/docs/
- Airflow UI: http://localhost:8080 (admin/admin123)

### Manual Setup (Alternative)

1. **Backend setup**:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

2. **Frontend setup**:
```bash
cd frontend
npm install
npm start
```

## 📊 Core Modules

### 1. Data Ingestion
- **Weighbridge Logs**: Track truck loads and material movement
- **Crush Status**: Monitor crushing plant operations
- **Expenses**: Track operational costs by category
- **Sales Data**: Record sales transactions and revenue

### 2. Analytics & KPIs
- **Production KPIs**: Throughput, efficiency, availability
- **Financial KPIs**: Revenue, costs, profit margins
- **Operational KPIs**: Equipment utilization, maintenance
- **Quality KPIs**: Grade, recovery rates, specifications

### 3. Predictive Analytics
- **Sales Forecasting**: Predict future sales based on historical data
- **Cost Prediction**: Estimate project costs and durations
- **Anomaly Detection**: Identify unusual patterns in operations
- **Trend Analysis**: Analyze long-term performance trends

### 4. Scenario Planning
- **Cost Scenarios**: What-if analysis for cost changes
- **Price Scenarios**: Impact of chrome price fluctuations
- **Operational Scenarios**: Production volume and efficiency changes
- **Sensitivity Analysis**: Identify key variables affecting profitability

### 5. Reporting
- **Automated Reports**: Scheduled generation and delivery
- **Custom Templates**: Configurable report layouts
- **Multiple Formats**: PDF, Excel, CSV, HTML exports
- **Role-Based Access**: Different reports for different user roles

### 6. Alert System
- **Threshold Alerts**: Monitor KPI thresholds
- **Trend Alerts**: Detect performance trends
- **Anomaly Alerts**: Identify unusual data patterns
- **Multi-Channel Notifications**: Email, SMS, Slack, Dashboard

### 7. Chatbot Interface
- **Natural Language Queries**: Ask questions in plain English
- **KPI Queries**: Get current KPI values and trends
- **Forecast Queries**: Request predictions and forecasts
- **Report Queries**: Generate reports through conversation

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the root directory:

```env
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://postgres:postgres123@postgres:5432/menilinks_bi
REDIS_URL=redis://redis:6379/0

# Airflow Settings
AIRFLOW__CORE__FERNET_KEY=your-fernet-key-here

# External Services
OPENAI_API_KEY=your-openai-api-key
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

### Database Configuration
The platform uses PostgreSQL with the following databases:
- `menilinks_bi`: Main application database
- `airflow_db`: Airflow metadata database

### Redis Configuration
Redis is used for:
- Celery task queue
- Django caching
- WebSocket channels
- Session storage

## 🧪 Testing

### Backend Tests
```bash
cd backend
python manage.py test
```

### Frontend Tests
```bash
cd frontend
npm test
```

### Integration Tests
```bash
docker-compose -f docker-compose.test.yml up --abort-on-container-exit
```

## 📈 Monitoring & Logging

### Application Monitoring
- **Django Debug Toolbar**: Development debugging
- **Sentry**: Error tracking and monitoring
- **Prometheus**: Metrics collection
- **Grafana**: Visualization and dashboards

### Logging
- **Application Logs**: Django and custom application logs
- **Airflow Logs**: ETL and ML pipeline logs
- **System Logs**: Container and infrastructure logs

## 🚀 Deployment

### Production Deployment

1. **Build Docker images**:
```bash
docker build -t menilinks-bi-frontend ./frontend
docker build -t menilinks-bi-backend ./backend
docker build -t menilinks-bi-airflow ./airflow
```

2. **Deploy to Kubernetes**:
```bash
kubectl apply -f k8s/
```

### Environment-Specific Configurations

#### Development
- Debug mode enabled
- Local database
- Development SSL certificates
- Hot reloading enabled

#### Staging
- Debug mode disabled
- Staging database
- SSL certificates
- Performance monitoring

#### Production
- Debug mode disabled
- Production database with replication
- SSL certificates
- Full monitoring and alerting
- Backup and disaster recovery

## 🔒 Security

### Authentication & Authorization
- **Multi-Factor Authentication**: TOTP-based 2FA
- **Role-Based Access Control**: Granular permissions
- **Session Management**: Secure session handling
- **Password Policies**: Strong password requirements

### Data Protection
- **Encryption at Rest**: AES-256 encryption
- **Encryption in Transit**: TLS 1.3
- **Data Masking**: Sensitive data protection
- **Audit Logging**: Complete activity tracking

### Network Security
- **Firewall Rules**: Restricted network access
- **VPN Access**: Secure remote access
- **Load Balancer**: SSL termination and DDoS protection
- **WAF**: Web Application Firewall

## 📚 API Documentation

### REST API
The platform provides a comprehensive REST API with the following endpoints:

- **Authentication**: `/api/v1/auth/`
- **Data Management**: `/api/v1/data/`
- **Analytics**: `/api/v1/analytics/`
- **Reports**: `/api/v1/reports/`
- **Alerts**: `/api/v1/alerts/`
- **Chatbot**: `/api/v1/chatbot/`
- **Scenarios**: `/api/v1/scenarios/`
- **ML Models**: `/api/v1/ml/`

### API Documentation
- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code
- Use ESLint and Prettier for JavaScript
- Write comprehensive tests
- Update documentation
- Follow conventional commits

## 📄 License

This project is proprietary software owned by Menilinks Mining Pty Ltd.

## 🆘 Support

### Getting Help
- **Documentation**: Check the `/docs` directory
- **Issues**: Create an issue in the repository
- **Email**: Contact the development team
- **Slack**: Join the development channel

### Common Issues
- **Database Connection**: Check PostgreSQL service status
- **Airflow DAGs**: Verify DAG file syntax and permissions
- **Frontend Build**: Clear node_modules and reinstall
- **Docker Issues**: Check container logs and resource limits

## 🔄 Updates & Maintenance

### Regular Maintenance Tasks
- **Database Backups**: Daily automated backups
- **Log Rotation**: Weekly log cleanup
- **Security Updates**: Monthly dependency updates
- **Performance Monitoring**: Continuous monitoring and optimization

### Version Updates
- **Major Updates**: Quarterly releases with new features
- **Minor Updates**: Monthly releases with improvements
- **Patch Updates**: Weekly releases with bug fixes

---

**Built with ❤️ for Menilinks Mining Pty Ltd**