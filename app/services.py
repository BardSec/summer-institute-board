"""Business logic for the message board — keep routes thin."""
from sqlalchemy import select

from .extensions import db
from .models import Message

MAX_AUTHOR_LEN = 80
MAX_BODY_LEN = 2000


def list_messages(limit=200):
    """Return the most recent messages, newest first."""
    stmt = select(Message).order_by(Message.created_at.desc()).limit(limit)
    return db.session.scalars(stmt).all()


def post_message(author, body):
    """Validate and persist a new message. Returns (message, error)."""
    author = (author or "").strip() or "Anonymous"
    body = (body or "").strip()

    if not body:
        return None, "Message can't be empty."
    if len(author) > MAX_AUTHOR_LEN:
        return None, f"Name must be {MAX_AUTHOR_LEN} characters or fewer."
    if len(body) > MAX_BODY_LEN:
        return None, f"Message must be {MAX_BODY_LEN} characters or fewer."

    message = Message(author=author, body=body)
    db.session.add(message)
    db.session.commit()
    return message, None
