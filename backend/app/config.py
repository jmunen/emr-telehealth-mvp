from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "Imara EMR Telehealth MVP"

    # Comma-separated list of allowed frontend origins, e.g.
    # FRONTEND_ORIGINS=http://localhost:5173,https://app.example.com
    frontend_origins: str = "http://localhost:5173"

    @property
    def frontend_origins_list(self) -> list[str]:
        return [o.strip() for o in self.frontend_origins.split(",") if o.strip()]


settings = Settings()
