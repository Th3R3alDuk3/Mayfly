from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # base URL exactly as the browser shows it
    public_url: str

    max_concurrent_sandboxes: int

    sandbox_image: str
    # indexes for pip/uv and npm in sessions; always reachable
    sandbox_index_url: str
    sandbox_npm_registry: str
    # IP:port for http and https traffic; empty for none
    sandbox_proxy: str = ""
    # MiB, whole vCPUs
    sandbox_memory: int
    sandbox_cpus: int
    # seconds without an open browser connection
    sandbox_idle_timeout: float
    # seconds; hard lifetime of each microVM
    sandbox_max_duration: int
    # comma-separated DOMAIN, *.DOMAIN or URLs
    sandbox_allow: str
    # sessions get it as MODEL_BASE_URL
    sandbox_model_url: str
    # sessions only see a placeholder
    sandbox_model_key: str = ""
    # comma-separated; empty = any
    sandbox_upload_extensions: str
    # bytes; per uploaded file
    sandbox_upload_max_bytes: int


settings = Settings()  # pyright: ignore[reportCallIssue]
