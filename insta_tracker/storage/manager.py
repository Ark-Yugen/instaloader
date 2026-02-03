"""Storage utilities for profile data."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any


def ensure_user_directory(base_dir: Path, user_id: int) -> Path:
    """Create and return the user-specific storage directory."""
    user_dir = base_dir / "users" / str(user_id)
    user_dir.mkdir(parents=True, exist_ok=True)
    return user_dir


def save_profile_json(user_dir: Path, profile: Dict[str, Any]) -> Path:
    """Save profile metadata to profile.json in the user directory."""
    profile_path = user_dir / "profile.json"
    with profile_path.open("w", encoding="utf-8") as handle:
        json.dump(profile, handle, indent=2, ensure_ascii=False)
    return profile_path
