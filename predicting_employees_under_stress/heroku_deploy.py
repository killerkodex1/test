#!/usr/bin/env python
"""
Heroku Deployment Helper for StressPredictor
Guides you through the deployment process step by step
"""

import subprocess
import sys
import os
import re

class Colors:
    """ANSI color codes"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    """Print a formatted header"""
    print(f"\n{Colors.CYAN}{Colors.BOLD}{'='*60}{Colors.RESET}")
    print(f"{Colors.CYAN}{Colors.BOLD}{text:^60}{Colors.RESET}")
    print(f"{Colors.CYAN}{Colors.BOLD}{'='*60}{Colors.RESET}\n")

def print_success(text):
    """Print success message"""
    print(f"{Colors.GREEN}✓ {text}{Colors.RESET}")

def print_error(text):
    """Print error message"""
    print(f"{Colors.RED}✗ {text}{Colors.RESET}")

def print_info(text):
    """Print info message"""
    print(f"{Colors.BLUE}ℹ {text}{Colors.RESET}")

def print_warning(text):
    """Print warning message"""
    print(f"{Colors.YELLOW}⚠ {text}{Colors.RESET}")

def run_command(cmd, description=""):
    """Run a shell command and return result"""
    if description:
        print_info(f"Running: {description}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            return True, result.stdout
        else:
            return False, result.stderr
    except Exception as e:
        return False, str(e)

def check_prerequisites():
    """Check if required tools are installed"""
    print_header("Checking Prerequisites")
    
    tools = {
        'heroku --version': 'Heroku CLI',
        'git --version': 'Git',
        'python --version': 'Python'
    }
    
    all_good = True
    for cmd, name in tools.items():
        success, output = run_command(cmd)
        if success:
            version = output.strip().split('\n')[0]
            print_success(f"{name}: {version}")
        else:
            print_error(f"{name} not found. Please install it.")
            all_good = False
    
    if not all_good:
        print_error("Please install missing tools and try again.")
        sys.exit(1)
    
    print_success("All prerequisites installed!")
    return True

def generate_secret_key():
    """Generate a Django secret key"""
    print_header("Generate Secret Key")
    print_info("Generating a secure secret key...")
    
    cmd = "python -c \"from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())\""
    success, output = run_command(cmd)
    
    if success:
        secret_key = output.strip()
        print_success(f"Generated SECRET_KEY:")
        print(f"\n{Colors.BOLD}{secret_key}{Colors.RESET}\n")
        print_warning("Save this key somewhere safe!")
        return secret_key
    else:
        print_error("Failed to generate secret key")
        return None

def heroku_login():
    """Login to Heroku"""
    print_header("Login to Heroku")
    print_info("Opening Heroku authentication in your browser...")
    
    success, output = run_command("heroku login", "Heroku Login")
    if success:
        print_success("Logged in successfully!")
        return True
    else:
        print_error("Login failed")
        return False

def create_app(app_name):
    """Create a Heroku app"""
    print_header("Create Heroku App")
    
    if not app_name:
        print_info("No app name provided. Heroku will generate one.")
        cmd = "heroku create"
    else:
        print_info(f"Creating app: {app_name}")
        cmd = f"heroku create {app_name}"
    
    success, output = run_command(cmd, "Creating Heroku App")
    
    if success:
        # Extract app name from output
        url_match = re.search(r'https://([^.]+)\.herokuapp\.com', output)
        if url_match:
            app = url_match.group(1)
            print_success(f"App created: {app}")
            return app
        return app_name
    else:
        print_error(f"Failed to create app: {output}")
        return None

def set_config(app_name, secret_key):
    """Set environment variables"""
    print_header("Configure Environment Variables")
    
    variables = {
        'SECRET_KEY': secret_key,
        'DEBUG': 'False',
        'ALLOWED_HOSTS': f'{app_name}.herokuapp.com'
    }
    
    for key, value in variables.items():
        cmd = f"heroku config:set {key}='{value}' -a {app_name}"
        success, output = run_command(cmd, f"Setting {key}")
        
        if success:
            print_success(f"Set {key}")
        else:
            print_error(f"Failed to set {key}: {output}")
            return False
    
    return True

def add_database(app_name):
    """Add PostgreSQL database"""
    print_header("Add PostgreSQL Database")
    
    print_info("Creating PostgreSQL database...")
    print_warning("Free tier has 10,000 row limit. Upgrade later if needed.")
    
    cmd = f"heroku addons:create heroku-postgresql:hobby-dev -a {app_name}"
    success, output = run_command(cmd, "Creating PostgreSQL")
    
    if success:
        print_success("PostgreSQL database created!")
        return True
    else:
        print_error(f"Failed to create database: {output}")
        return False

def deploy_code(app_name):
    """Deploy code to Heroku"""
    print_header("Deploy Code to Heroku")
    
    # Check if git repo exists
    if not os.path.exists('.git'):
        print_info("Initializing git repository...")
        run_command("git init", "Initializing Git")
        run_command("git add .", "Adding files")
        run_command("git commit -m 'Initial commit for Heroku deployment'", "Creating commit")
    
    # Add Heroku remote
    print_info("Adding Heroku remote...")
    run_command(f"heroku git:remote -a {app_name}", "Adding remote")
    
    # Push to Heroku
    print_info("Pushing code to Heroku... (this may take a few minutes)")
    success, output = run_command("git push heroku main", "Deploying code")
    
    if success or "deployed to Heroku" in output:
        print_success("Code deployed successfully!")
        return True
    else:
        # Try master branch
        print_warning("Main branch not found, trying master...")
        success, output = run_command("git push heroku master", "Deploying code")
        if success or "deployed to Heroku" in output:
            print_success("Code deployed successfully!")
            return True
        else:
            print_error(f"Deployment failed: {output}")
            return False

def run_migrations(app_name):
    """Run Django migrations"""
    print_header("Run Database Migrations")
    
    print_info("Running migrations... ")
    cmd = f"heroku run python manage.py migrate -a {app_name}"
    success, output = run_command(cmd, "Running migrations")
    
    if success:
        print_success("Migrations completed!")
        return True
    else:
        print_error(f"Migrations failed: {output}")
        return False

def check_app_status(app_name):
    """Check app status"""
    print_header("Check App Status")
    
    success, output = run_command(f"heroku ps -a {app_name}", "Checking processes")
    
    if success:
        if 'web' in output:
            print_success("App is running!")
            print(output)
        else:
            print_warning("App may not be running yet. Try again in a moment.")
    else:
        print_error("Failed to check status")

def open_app(app_name):
    """Open app in browser"""
    print_header("Open Your App")
    
    url = f"https://{app_name}.herokuapp.com"
    print_success(f"Your app is live at: {url}")
    print_info("Opening in browser...")
    
    import webbrowser
    webbrowser.open(url)

def main():
    """Main deployment flow"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}")
    print("╔════════════════════════════════════════════════════════╗")
    print("║  🚀 StressPredictor - Heroku Deployment Helper         ║")
    print("║     Complete guided deployment setup                  ║")
    print("╚════════════════════════════════════════════════════════╝")
    print(Colors.RESET)
    
    # Check prerequisites
    if not check_prerequisites():
        sys.exit(1)
    
    # Get app name
    print_header("App Configuration")
    app_name = input(f"{Colors.CYAN}Enter Heroku app name (or press Enter for auto-generated): {Colors.RESET}")
    
    # Login
    if not heroku_login():
        sys.exit(1)
    
    # Generate secret key
    secret_key = generate_secret_key()
    if not secret_key:
        sys.exit(1)
    
    # Create app
    app_name = create_app(app_name)
    if not app_name:
        sys.exit(1)
    
    # Set config
    if not set_config(app_name, secret_key):
        sys.exit(1)
    
    # Add database
    if not add_database(app_name):
        sys.exit(1)
    
    # Deploy code
    if not deploy_code(app_name):
        sys.exit(1)
    
    # Run migrations
    if not run_migrations(app_name):
        print_warning("Migrations failed, but app may still work. Check logs.")
    
    # Check status
    check_app_status(app_name)
    
    # Open app
    open_app(app_name)
    
    # Final summary
    print_header("Deployment Complete! 🎉")
    print(f"{Colors.GREEN}{Colors.BOLD}Your app is now live!{Colors.RESET}\n")
    print(f"{Colors.BOLD}App URL:{Colors.RESET} https://{app_name}.herokuapp.com")
    print(f"{Colors.BOLD}Dashboard:{Colors.RESET} https://{app_name}.herokuapp.com/admin")
    print(f"{Colors.BOLD}Logs:{Colors.RESET} heroku logs -t -a {app_name}\n")
    
    print_info("Next steps:")
    print("  1. Test your app in the browser")
    print("  2. Create admin user: heroku run python manage.py createsuperuser -a " + app_name)
    print("  3. Monitor logs: heroku logs -t -a " + app_name)
    print("  4. Train model (optional): heroku run python train_xgboost_model.py -a " + app_name)
    print()

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Deployment cancelled by user.{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}Error: {str(e)}{Colors.RESET}")
        sys.exit(1)
