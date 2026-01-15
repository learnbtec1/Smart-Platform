from . import assessments, chat, virtual_tutor

"""API package for backend routes."""

# Re-export commonly used helpers so tests that import `app.api.deps`
# can still work with the legacy import path.
from app import deps  # noqa: F401

from . import assessments, chat

# package for api routers
