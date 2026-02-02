"""
Setup verification script.

This script checks that all dependencies and services are properly configured.
Run this after installation to verify the setup.
"""

import sys
import os


def check_python_version():
    """Check Python version."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} (Requires 3.8+)")
        return False


def check_dependencies():
    """Check if required packages are installed."""
    print("\nChecking dependencies...")
    required_packages = [
        'flask',
        'flask_sqlalchemy',
        'flask_socketio',
        'flask_login',
        'redis',
        'celery',
        'pytest',
        'hypothesis'
    ]
    
    all_installed = True
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package} (installed)")
        except ImportError:
            print(f"✗ {package} (missing)")
            all_installed = False
    
    return all_installed


def check_redis():
    """Check Redis connection."""
    print("\nChecking Redis connection...")
    try:
        import redis
        client = redis.from_url('redis://localhost:6379/0')
        client.ping()
        print("✓ Redis connection (OK)")
        return True
    except Exception as e:
        print(f"✗ Redis connection (Failed: {e})")
        print("  Make sure Redis server is running: redis-server")
        return False


def check_env_file():
    """Check if .env file exists."""
    print("\nChecking environment configuration...")
    if os.path.exists('.env'):
        print("✓ .env file (exists)")
        return True
    else:
        print("✗ .env file (missing)")
        print("  Copy .env.example to .env and configure it")
        return False


def check_directories():
    """Check if required directories exist."""
    print("\nChecking directories...")
    directories = ['uploads/videos', 'uploads/thumbnails', 'logs']
    
    all_exist = True
    for directory in directories:
        if os.path.exists(directory):
            print(f"✓ {directory}/ (exists)")
        else:
            print(f"✗ {directory}/ (missing - will be created on first run)")
    
    return True  # Not critical, will be created automatically


def check_app_creation():
    """Check if Flask app can be created."""
    print("\nChecking Flask application...")
    try:
        from app import create_app
        app = create_app('testing')
        print("✓ Flask application (can be created)")
        return True
    except Exception as e:
        print(f"✗ Flask application (Failed: {e})")
        return False


def main():
    """Run all checks."""
    print("=" * 60)
    print("Video Hosting Platform - Setup Verification")
    print("=" * 60)
    
    checks = [
        check_python_version(),
        check_dependencies(),
        check_redis(),
        check_env_file(),
        check_directories(),
        check_app_creation()
    ]
    
    print("\n" + "=" * 60)
    if all(checks):
        print("✓ All checks passed! Setup is complete.")
        print("\nYou can now run the application:")
        print("  python run.py")
    else:
        print("✗ Some checks failed. Please fix the issues above.")
        print("\nSetup instructions:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Start Redis: redis-server")
        print("  3. Copy .env.example to .env and configure")
        print("  4. Run this script again to verify")
    print("=" * 60)


if __name__ == '__main__':
    main()
