# Host-only overrides (git-excluded). Production on 14.225.216.12 behind Caddy.
from .settings import *  # noqa: F401,F403

STATIC_ROOT = BASE_DIR / "staticfiles"  # collectstatic target, served by Caddy at /static/
