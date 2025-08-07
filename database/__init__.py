# database/__init__.py

from .mongodb import db, users_collection, password_reset_collection

# Optional: If you're using MySQL logging, import the logger
try:
    from .mysql_logger import log_event
except ImportError:
    log_event = lambda *args, **kwargs: None  # Dummy fallback
