from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Creates a configuration manager.
    Later handling 
    Database URL
    Model Key
    JWT Secret
    Redis URL
    AWS Credentials
    """

    PROJECT_NAME: str = "Enterprise AI Knowledge Platform"

    VERSION: str = "1.0.0"

    API_PREFIX: str = "/api/v1"

    DEBUG: bool = True


    class Config:
        env_file = ".env"


settings = Settings()