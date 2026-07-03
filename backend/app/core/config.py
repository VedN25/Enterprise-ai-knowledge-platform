"""
=========================================================
Application Configuration Module
=========================================================

Purpose:
--------
This file manages all configuration values required
by the backend application.

It loads values from environment variables (.env)
and exposes them through a single settings object.

Examples:
- Project name
- API version
- Database URL
- Secret keys
- AI provider keys


Architecture Flow:

.env file

    ↓

config.py (Settings class)

    ↓

settings object

    ↓

Application files

=========================================================
"""


from pydantic_settings import BaseSettings



class Settings(BaseSettings):

    """
    Central configuration manager.

    BaseSettings automatically reads values from:
    
    - Environment variables
    - .env file


    Example:

    .env:

    PROJECT_NAME="Enterprise AI Knowledge Platform"


    Access:

    settings.PROJECT_NAME
    """


    # -----------------------------
    # Application Settings
    # -----------------------------

    PROJECT_NAME: str

    VERSION: str

    DEBUG: bool


    # -----------------------------
    # API Settings
    # -----------------------------

    API_PREFIX: str



    class Config:

        """
        Defines where configuration values
        should be loaded from.
        """

        env_file = ".env"



# ------------------------------------------------------
# Global Settings Object
# ------------------------------------------------------
#
# This object is imported everywhere in the application.
#
# Example:
#
# from app.core.config import settings
#
# print(settings.PROJECT_NAME)


settings = Settings()