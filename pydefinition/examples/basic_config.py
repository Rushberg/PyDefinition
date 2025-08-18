"""
Basic Configuration Example

This example demonstrates the basic usage of PyDefinition for application configuration.
"""

import os

# Note: This example assumes you have installed the pydefinition package
# If running from the repository, install it with: pip install -e .
try:
    from pydefinition import EnvVar, parse_bool, parse_int, Required
except ImportError:
    print("Error: pydefinition package not found.")
    print("Please install it with: pip install pydefinition")
    print("Or for development: pip install -e .")
    import sys
    sys.exit(1)

# Set some environment variables for demonstration
os.environ["APP_CONFIG_PORT"] = "5000"
os.environ["APP_CONFIG_DEBUG"] = "true"
# Note: APP_CONFIG_API_KEY is intentionally not set to demonstrate Required behavior

class AppConfig:
    """Basic application configuration using environment variables."""
    
    # Basic usage with default value and type casting
    PORT = EnvVar(default=8080, cast=parse_int)
    
    # Required environment variable (will raise KeyError if not set)
    API_KEY = EnvVar(default=Required)
    
    # Boolean parsing
    DEBUG = EnvVar(default=False, cast=parse_bool)
    
    # Custom name for environment variable
    DATABASE_URL = EnvVar(default="sqlite:///app.db", name="DB_URL")


def main():
    """Demonstrate the usage of the configuration."""
    config = AppConfig()
    
    # Access configuration values
    print(f"Port: {config.PORT}")  # Will read from APP_CONFIG_PORT (5000)
    print(f"Debug mode: {config.DEBUG}")  # Will read from APP_CONFIG_DEBUG (true)
    
    try:
        # This will raise KeyError because APP_CONFIG_API_KEY is not set
        print(f"API Key: {config.API_KEY}")
    except KeyError as e:
        print(f"Error: {e}")
    
    # This will use the default value
    print(f"Database URL: {config.DATABASE_URL}")  # Will use default "sqlite:///app.db"
    
    # Override a value
    config.PORT = 9000
    print(f"Updated Port: {config.PORT}")  # Will show 9000


if __name__ == "__main__":
    main()