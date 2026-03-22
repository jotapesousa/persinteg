from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações da aplicação carregadas via variáveis de ambiente."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # Banco de dados
    DATABASE_URL: str = "postgresql://persint:persint_secret@db:5432/persint_db"

    # Aplicação
    APP_NAME: str = "PersInt API"
    DEBUG: bool = True


settings = Settings()
