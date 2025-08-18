import os
from pydefinition import EnvVar, parse_int, dotted_to_env

def test_dotted_to_env():
    assert dotted_to_env("Config.General", "LOGS_DIR", 1) == "GENERAL_LOGS_DIR"
    assert dotted_to_env("Config.AUTH", "IDM_BASE_URL", 2) == "CONFIG_AUTH_IDM_BASE_URL"

def test_env_var_cast(monkeypatch):
    class Example:
        PORT = EnvVar(default=8080, cast=parse_int, nest=1)

    key = dotted_to_env("Example", "PORT", 1)
    monkeypatch.setenv(key, "9090")
    assert Example.PORT == 9090
