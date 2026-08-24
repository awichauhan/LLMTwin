from app.core.config import Settings


def test_settings_load_environment_variables(monkeypatch) -> None:
    monkeypatch.setenv("POSTGRES_PASSWORD", "test_password")
    monkeypatch.setenv("POSTGRES_PORT", "15432")

    settings = Settings(_env_file=None)

    assert settings.postgres_password.get_secret_value() == "test_password"
    assert settings.postgres_port == 15432
    assert str(settings.postgres_password) == "**********"