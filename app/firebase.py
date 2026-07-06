"""Firebase Admin SDK initialisation (singleton)."""

import json
from functools import lru_cache

import firebase_admin
from firebase_admin import credentials, firestore

from .config import Settings, get_settings


@lru_cache
def get_firestore_client():
    """Initialise Firebase once and return the Firestore client."""
    settings: Settings = get_settings()

    if firebase_admin._DEFAULT_APP_NAME in firebase_admin._apps:
        return firestore.client()

    if settings.firebase_credentials_path:
        cred = credentials.Certificate(settings.firebase_credentials_path)
    elif settings.firebase_credentials_json:
        cred = credentials.Certificate(json.loads(settings.firebase_credentials_json))
    else:
        raise RuntimeError(
            "Firebase credentials not configured. "
            "Set FIREBASE_CREDENTIALS_PATH or FIREBASE_CREDENTIALS_JSON in .env."
        )

    firebase_admin.initialize_app(cred)
    return firestore.client()
