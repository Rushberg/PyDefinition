"""
Nested Configuration Example

This example demonstrates how to use PyDefinition with nested class configurations,
allowing for hierarchical organization of environment variables like AUTH.USER.NAME.
"""

import os

# Set some environment variables for demonstration
os.environ["AUTH_USER_NAME"] = "admin"
os.environ["AUTH_USER_ENABLED"] = "true"
os.environ["AUTH_SETTINGS_TIMEOUT"] = "300"
os.environ["AUTH_SETTINGS_RETRY_COUNT"] = "3"
os.environ["AUTH_API_KEY"] = "secret-key-12345"

try:
    from pydefinition import EnvVar, parse_bool, parse_int, Required
except ImportError:
    print("Error: pydefinition package not found.")
    print("Please install it with: pip install pydefinition")
    print("Or for development: pip install -e .")
    import sys
    sys.exit(1)

class Auth:
    """Authentication configuration with nested classes."""
    
    class User:
        """User-specific authentication settings."""
        
        # These will be accessed as Auth.User.NAME and Auth.User.ENABLED
        # nest=0 means use the full class path (Auth.User.NAME -> AUTH_USER_NAME)
        NAME = EnvVar(default="guest", nest=0)
        ENABLED = EnvVar(default=False, cast=parse_bool, nest=0)
    
    class Settings:
        """General authentication settings."""
        
        # These will be accessed as Auth.Settings.TIMEOUT and Auth.Settings.RETRY_COUNT
        # nest=0 means use the full class path (Auth.Settings.TIMEOUT -> AUTH_SETTINGS_TIMEOUT)
        TIMEOUT = EnvVar(default=60, cast=parse_int, nest=0)
        RETRY_COUNT = EnvVar(default=1, cast=parse_int, nest=0)
    
    # Direct attribute of Auth class
    # nest=0 means use the full class path (Auth.API_KEY -> AUTH_API_KEY)
    API_KEY = EnvVar(default=Required, nest=0)


def main():
    """Demonstrate the usage of nested configuration."""
    # Print environment variables for debugging
    print("Environment variables:")
    for key, value in os.environ.items():
        if key.startswith("AUTH"):
            print(f"  {key} = {value}")
    
    # Access nested configuration values
    print("\nAccessing configuration values:")
    print(f"User name: {Auth.User.NAME}")  # Will read from AUTH_USER_NAME
    print(f"User enabled: {Auth.User.ENABLED}")  # Will read from AUTH_USER_ENABLED
    
    print(f"Auth timeout: {Auth.Settings.TIMEOUT}")  # Will read from AUTH_SETTINGS_TIMEOUT
    print(f"Auth retry count: {Auth.Settings.RETRY_COUNT}")  # Will read from AUTH_SETTINGS_RETRY_COUNT
    
    # This will raise an error if API_KEY is not found
    try:
        print(f"API Key: {Auth.API_KEY}")  # Will read from AUTH_API_KEY
    except KeyError as e:
        print(f"Error: {e}")
    
    # You can also create instances if needed
    auth_config = Auth()
    user_config = Auth.User()
    
    # Values are the same whether accessed via class or instance
    print(f"Same user name via instance: {user_config.NAME}")
    
    # You can override values on instances
    user_config.NAME = "custom-user"
    print(f"Modified user name: {user_config.NAME}")
    print(f"Original class value unchanged: {Auth.User.NAME}")


if __name__ == "__main__":
    main()