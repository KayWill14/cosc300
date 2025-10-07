#!/usr/bin/env python3
"""
Demonstration script for the Enhanced Natural Language Query (NLQ) & Auto-Report Generator
This script shows how the system processes various types of natural language queries
"""

import sys
import os
import json
from datetime import datetime

# Add the backend directory to Python path
sys.path.append('/home/d4rk_m3ta/Desktop/COSC300 BI Platform/menilinks-bi-platform/backend')

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'menilinks_bi.settings')
import django
django.setup()

from chatbot.nlq_parser import NLQParser, QueryType
from chatbot.query_builder import QueryBuilder
from chatbot.visualization_engine import VisualizationEngine, ChartConfig, TableConfig, ReportConfig
from chatbot.services import BIChatbotService


def demo_nlq_parser():
    """Demonstrate the NLQ Parser capabilities"""
    print("=" * 60)
    print("NLQ PARSER DEMONSTRATION")
    print("=" * 60)
    
    parser = NLQParser()
    
    test_queries = [
        "What is our net profit for March 2024?",
        "Show monthly revenue trend for 2024",
        "Compare revenue vs cost for East and West regions",
        "Top 5 customers by revenue this year",
        "Sales for ChromeX in North region between Jan and Mar 2025",
        "Generate a PDF report of last quarter: summary KPIs, revenue trend, top 5 customers",
        "Forecast revenue next 3 months for East region"
    ]
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        print("-" * 50)
        
        parsed = parser.parse(query)
        
        print(f"Query Type: {parsed.query_type.value}")
        print(f"Confidence: {parsed.confidence:.2f}")
        print(f"Metrics: {[metric.name for metric in parsed.metrics]}")
        
        if parsed.time_range:
            if parsed.time_range.start_date and parsed.time_range.end_date:
                print(f"Time Range: {parsed.time_range.start_date.date()} to {parsed.time_range.end_date.date()}")
            elif parsed.time_range.relative_period:
                print(f"Time Range: {parsed.time_range.relative_period}")
        
        if parsed.filters:
            print(f"Filters: {[(f.field, f.operator, f.value) for f in parsed.filters]}")
        
        if parsed.group_by:
            print(f"Group By: {[g.field for g in parsed.group_by]}")
        
        if parsed.report_sections:
            print(f"Report Sections: {parsed.report_sections}")


def demo_query_builder():
    """Demonstrate the Query Builder capabilities"""
    print("\n" + "=" * 60)
    print("QUERY BUILDER DEMONSTRATION")
    print("=" * 60)
    
    parser = NLQParser()
    query_builder = QueryBuilder()
    
    test_queries = [
        "What is our net profit for March 2024?",
        "Show monthly revenue trend for 2024",
        "Top 5 customers by revenue this year"
    ]
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        print("-" * 50)
        
        parsed = parser.parse(query)
        print(f"Parsed Query Type: {parsed.query_type.value}")
        print(f"Confidence: {parsed.confidence:.2f}")
        
        # Note: In a real scenario, this would connect to the database
        # For demo purposes, we'll show the structure
        try:
            result = query_builder.build_query(parsed)
            print(f"Query Result Type: {result.get('query_type', 'N/A')}")
            print(f"Result Confidence: {result.get('confidence', 0.0):.2f}")
            
            if 'error' in result:
                print(f"Error: {result['error']}")
            else:
                print("Query built successfully!")
                
        except Exception as e:
            print(f"Query building error: {str(e)}")


def demo_visualization_engine():
    """Demonstrate the Visualization Engine capabilities"""
    print("\n" + "=" * 60)
    print("VISUALIZATION ENGINE DEMONSTRATION")
    print("=" * 60)
    
    engine = VisualizationEngine()
    
    # Demo chart generation
    print("\n1. Chart Generation Demo")
    print("-" * 30)
    
    chart_config = ChartConfig(
        chart_type='line',
        title='Revenue Trend 2024',
        x_axis='date',
        y_axis='value',
        data=[
            {'date': '2024-01-01', 'value': 1000000},
            {'date': '2024-02-01', 'value': 1200000},
            {'date': '2024-03-01', 'value': 1100000},
            {'date': '2024-04-01', 'value': 1300000}
        ]
    )
    
    chart_result = engine.generate_chart(chart_config)
    print(f"Chart Generation: {'Success' if chart_result['success'] else 'Failed'}")
    if chart_result['success']:
        print(f"Chart Type: {chart_result['chart_type']}")
        print(f"Title: {chart_result['title']}")
        print(f"Data Points: {len(chart_result['data']['data']['x'])}")
    
    # Demo table generation
    print("\n2. Table Generation Demo")
    print("-" * 30)
    
    table_config = TableConfig(
        title='Top 5 Customers by Revenue',
        headers=['Rank', 'Customer', 'Revenue (ZAR)'],
        data=[
            [1, 'Customer A', '2,500,000'],
            [2, 'Customer B', '2,200,000'],
            [3, 'Customer C', '1,800,000'],
            [4, 'Customer D', '1,500,000'],
            [5, 'Customer E', '1,200,000']
        ]
    )
    
    table_result = engine.generate_table(table_config)
    print(f"Table Generation: {'Success' if table_result['success'] else 'Failed'}")
    if table_result['success']:
        print(f"Table Title: {table_result['title']}")
        print(f"Headers: {table_result['headers']}")
        print(f"Rows: {len(table_result['data'])}")
    
    # Demo report generation
    print("\n3. Report Generation Demo")
    print("-" * 30)
    
    report_config = ReportConfig(
        title='Q1 2024 Business Intelligence Report',
        sections=[
            {
                'type': 'kpi',
                'title': 'Executive Summary',
                'kpi_data': {
                    'revenue': 4500000,
                    'net_profit': 1200000,
                    'total_expense': 3300000
                }
            },
            {
                'type': 'chart',
                'title': 'Revenue Trend',
                'chart_config': {
                    'chart_type': 'line',
                    'title': 'Monthly Revenue Trend',
                    'x_axis': 'date',
                    'y_axis': 'value',
                    'data': [
                        {'date': '2024-01-01', 'value': 1000000},
                        {'date': '2024-02-01', 'value': 1200000},
                        {'date': '2024-03-01', 'value': 1100000}
                    ]
                }
            }
        ],
        format='html'
    )
    
    report_result = engine.generate_report(report_config)
    print(f"Report Generation: {'Success' if report_result['success'] else 'Failed'}")
    if report_result['success']:
        print(f"Report Title: {report_result['title']}")
        print(f"Format: {report_result['format']}")
        print(f"Sections: {report_result['sections_count']}")


def demo_complete_workflow():
    """Demonstrate the complete NLQ workflow"""
    print("\n" + "=" * 60)
    print("COMPLETE NLQ WORKFLOW DEMONSTRATION")
    print("=" * 60)
    
    chatbot_service = BIChatbotService()
    
    test_queries = [
        "What is our net profit for March 2024?",
        "Show monthly revenue trend for 2024",
        "Generate a PDF report of last quarter: summary KPIs, revenue trend, top 5 customers"
    ]
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        print("-" * 50)
        
        try:
            response = chatbot_service.process_query(
                user_id='demo_user',
                session_id='demo_session',
                message=query,
                user_role='Demo',
                ip_address='127.0.0.1',
                user_agent='Demo Script'
            )
            
            print(f"Response: {response['reply']}")
            print(f"Query Type: {response.get('query_type', 'N/A')}")
            print(f"Confidence: {response.get('confidence', 0.0):.2f}")
            print(f"Model Version: {response.get('model_version', 'N/A')}")
            print(f"Data Available: {response.get('data_available', False)}")
            print(f"Processing Time: {response.get('processing_time', 0.0):.3f}s")
            
            if response.get('visualizations'):
                print(f"Visualizations: {len(response['visualizations'])} generated")
            
            if response.get('tables'):
                print(f"Tables: {len(response['tables'])} generated")
            
            if response.get('reports'):
                print(f"Reports: {len(response['reports'])} generated")
            
            if response.get('sources'):
                print(f"Data Sources: {', '.join(response['sources'])}")
                
        except Exception as e:
            print(f"Error processing query: {str(e)}")


def demo_api_endpoints():
    """Demonstrate the API endpoints structure"""
    print("\n" + "=" * 60)
    print("API ENDPOINTS DEMONSTRATION")
    print("=" * 60)
    
    endpoints = [
        {
            'endpoint': '/api/v1/chatbot/chat/enhanced/',
            'method': 'POST',
            'description': 'Enhanced chat endpoint with NLQ capabilities',
            'example_request': {
                'message': 'What is our net profit for March 2024?',
                'session_id': 'session_123'
            }
        },
        {
            'endpoint': '/api/v1/chatbot/nlq/parse/',
            'method': 'POST',
            'description': 'Parse natural language query',
            'example_request': {
                'query': 'Show monthly revenue trend for 2024'
            }
        },
        {
            'endpoint': '/api/v1/chatbot/nlq/build/',
            'method': 'POST',
            'description': 'Build query from natural language',
            'example_request': {
                'query': 'Top 5 customers by revenue this year'
            }
        },
        {
            'endpoint': '/api/v1/chatbot/visualization/',
            'method': 'POST',
            'description': 'Generate visualization',
            'example_request': {
                'type': 'chart',
                'chart_type': 'line',
                'title': 'Revenue Trend',
                'data': [{'date': '2024-01-01', 'value': 1000000}]
            }
        },
        {
            'endpoint': '/api/v1/chatbot/report/download/',
            'method': 'POST',
            'description': 'Download generated report',
            'example_request': {
                'report_data': {'title': 'Q1 Report', 'sections': []},
                'format': 'pdf'
            }
        },
        {
            'endpoint': '/api/v1/chatbot/data/validate/',
            'method': 'GET',
            'description': 'Get available data schema and validation rules',
            'example_request': None
        },
        {
            'endpoint': '/api/v1/chatbot/nlq/examples/',
            'method': 'GET',
            'description': 'Get NLQ examples and help',
            'example_request': None
        }
    ]
    
    for endpoint in endpoints:
        print(f"\n{endpoint['method']} {endpoint['endpoint']}")
        print(f"Description: {endpoint['description']}")
        if endpoint['example_request']:
            print(f"Example Request: {json.dumps(endpoint['example_request'], indent=2)}")
        print("-" * 50)


def main():
    """Main demonstration function"""
    print("Enhanced Natural Language Query (NLQ) & Auto-Report Generator")
    print("Demonstration Script")
    print("=" * 60)
    print(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # Run demonstrations
        demo_nlq_parser()
        demo_query_builder()
        demo_visualization_engine()
        demo_complete_workflow()
        demo_api_endpoints()
        
        print("\n" + "=" * 60)
        print("DEMONSTRATION COMPLETED SUCCESSFULLY")
        print("=" * 60)
        print("\nThe Enhanced NLQ system is ready for use!")
        print("\nKey Features Demonstrated:")
        print("✓ Natural Language Query Parsing")
        print("✓ Deterministic Query Building")
        print("✓ Visualization Generation")
        print("✓ Report Generation")
        print("✓ Complete Workflow Integration")
        print("✓ API Endpoints")
        print("\nNext Steps:")
        print("1. Start the Django server: python manage.py runserver")
        print("2. Access the frontend interface")
        print("3. Test with real business data")
        print("4. Configure authentication and permissions")
        print("5. Set up monitoring and logging")
        
    except Exception as e:
        print(f"\nError during demonstration: {str(e)}")
        print("Please check the system configuration and dependencies.")


if __name__ == '__main__':
    main()
