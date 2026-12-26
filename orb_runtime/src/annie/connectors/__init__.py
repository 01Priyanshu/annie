"""Data source connectors for Deep Research."""

from annie.connectors._stubs import (
    Attachment,
    BaseConnector,
    Document,
    SyncStatus,
)
from annie.connectors.store import KnowledgeStore

__all__ = ["Attachment", "BaseConnector", "Document", "KnowledgeStore", "SyncStatus"]

# Auto-register built-in connectors
import annie.connectors.obsidian  # noqa: F401

try:
    import annie.connectors.gmail  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.gmail_imap  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.gdrive  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import annie.connectors.notion  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.granola  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.gcontacts  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.imessage  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.apple_notes  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.apple_music  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.apple_contacts  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.apple_calendar  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.slack_connector  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.outlook  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.imap  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.gcalendar  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.dropbox  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import annie.connectors.whatsapp  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.oura  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.apple_health  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.strava  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.spotify  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.google_tasks  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.weather  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.github_notifications  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.hackernews  # noqa: F401
except ImportError:
    pass

try:
    import annie.connectors.news_rss  # noqa: F401
except ImportError:
    pass
