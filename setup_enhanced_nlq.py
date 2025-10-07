#!/usr/bin/env python3
"""
Setup script for the Enhanced Natural Language Query (NLQ) & Auto-Report Generator
This script helps set up the system and verify all components are working correctly
"""

import os
import sys
import subprocess
import importlib
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    print("Checking Python version...")
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} is compatible")
    return True

def check_dependencies():
    """Check if required dependencies are installed"""
    print("\nChecking dependencies...")
    
    required_packages = [
        'django',
        'djangorestframework',
        'matplotlib',
        'seaborn',
        'pandas',
        'numpy',
        'requests'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package} is installed")
        except ImportError:
            print(f"❌ {package} is missing")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\nMissing packages: {', '.join(missing_packages)}")
        print("Install them with: pip install " + " ".join(missing_packages))
        return False
    
    return True

def check_django_setup():
    """Check if Django is properly set up"""
    print("\nChecking Django setup...")
    
    try:
        # Add backend to path
        backend_path = Path(__file__).parent / 'backend'
        if backend_path.exists():
            sys.path.insert(0, str(backend_path))
            print("✅ Backend path added to Python path")
        else:
            print("❌ Backend directory not found")
            return False
        
        # Set Django settings
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'menilinks_bi.settings')
        
        # Setup Django
        import django
        django.setup()
        print("✅ Django setup completed")
        
        # Check if chatbot app is in INSTALLED_APPS
        from django.conf import settings
        if 'chatbot' in settings.INSTALLED_APPS:
            print("✅ Chatbot app is in INSTALLED_APPS")
        else:
            print("❌ Chatbot app not found in INSTALLED_APPS")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Django setup failed: {str(e)}")
        return False

def check_nlq_components():
    """Check if NLQ components can be imported"""
    print("\nChecking NLQ components...")
    
    components = [
        'chatbot.nlq_parser',
        'chatbot.query_builder',
        'chatbot.visualization_engine',
        'chatbot.services'
    ]
    
    for component in components:
        try:
            importlib.import_module(component)
            print(f"✅ {component} imported successfully")
        except ImportError as e:
            print(f"❌ Failed to import {component}: {str(e)}")
            return False
    
    return True

def run_migrations():
    """Run Django migrations"""
    print("\nRunning Django migrations...")
    
    try:
        # Change to backend directory
        backend_path = Path(__file__).parent / 'backend'
        os.chdir(backend_path)
        
        # Run migrations
        result = subprocess.run(['python', 'manage.py', 'makemigrations', 'chatbot'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Chatbot migrations created")
        else:
            print(f"⚠️  Migration creation: {result.stderr}")
        
        result = subprocess.run(['python', 'manage.py', 'migrate'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Database migrations applied")
        else:
            print(f"❌ Migration failed: {result.stderr}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Migration failed: {str(e)}")
        return False

def test_nlq_system():
    """Test the NLQ system with a simple query"""
    print("\nTesting NLQ system...")
    
    try:
        from chatbot.nlq_parser import NLQParser
        from chatbot.services import BIChatbotService
        
        # Test parser
        parser = NLQParser()
        parsed = parser.parse("What is our net profit for March 2024?")
        print(f"✅ Parser test: Query type = {parsed.query_type.value}, Confidence = {parsed.confidence:.2f}")
        
        # Test chatbot service
        service = BIChatbotService()
        print("✅ Chatbot service initialized")
        
        return True
        
    except Exception as e:
        print(f"❌ NLQ system test failed: {str(e)}")
        return False

def create_sample_data():
    """Create sample data for testing"""
    print("\nCreating sample data...")
    
    try:
        from django.contrib.auth.models import User
        from chatbot.models import ChatSession, ChatMessage
        
        # Create a test user if it doesn't exist
        user, created = User.objects.get_or_create(
            username='testuser',
            defaults={
                'email': 'test@example.com',
                'first_name': 'Test',
                'last_name': 'User'
            }
        )
        if created:
            user.set_password('testpass123')
            user.save()
            print("✅ Test user created")
        else:
            print("✅ Test user already exists")
        
        return True
        
    except Exception as e:
        print(f"❌ Sample data creation failed: {str(e)}")
        return False

def main():
    """Main setup function"""
    print("Enhanced Natural Language Query (NLQ) & Auto-Report Generator")
    print("Setup Script")
    print("=" * 60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Django Setup", check_django_setup),
        ("NLQ Components", check_nlq_components),
        ("Database Migrations", run_migrations),
        ("Sample Data", create_sample_data),
        ("NLQ System Test", test_nlq_system)
    ]
    
    all_passed = True
    
    for check_name, check_func in checks:
        try:
            if not check_func():
                all_passed = False
        except Exception as e:
            print(f"❌ {check_name} check failed with error: {str(e)}")
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("🎉 SETUP COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("\nThe Enhanced NLQ system is ready to use!")
        print("\nNext steps:")
        print("1. Start the Django server:")
        print("   cd backend && python manage.py runserver")
        print("\n2. Access the frontend interface")
        print("\n3. Test the system with the demo script:")
        print("   python demo_nlq_system.py")
        print("\n4. Configure authentication and permissions")
        print("\n5. Set up monitoring and logging")
        print("\nAPI Endpoints:")
        print("- POST /api/v1/chatbot/chat/enhanced/")
        print("- POST /api/v1/chatbot/nlq/parse/")
        print("- POST /api/v1/chatbot/visualization/")
        print("- POST /api/v1/chatbot/report/download/")
        print("- GET /api/v1/chatbot/data/validate/")
        print("- GET /api/v1/chatbot/nlq/examples/")
    else:
        print("❌ SETUP FAILED")
        print("=" * 60)
        print("\nPlease fix the issues above and run the setup script again.")
        print("\nCommon solutions:")
        print("1. Install missing dependencies: pip install -r requirements.txt")
        print("2. Check Django configuration in settings.py")
        print("3. Ensure database is properly configured")
        print("4. Check file permissions and paths")
    
    return all_passed

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
