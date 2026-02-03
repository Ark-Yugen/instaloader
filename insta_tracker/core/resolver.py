"""Resolve Instagram usernames into profile metadata."""
from __future__ import annotations

from typing import Dict, Any

import instaloader


def resolve_profile(
    loader: instaloader.Instaloader,
    username: str,
) -> Dict[str, Any]:
    """Resolve a username to profile details.

    Raises instaloader exceptions if the profile cannot be resolved.
    """
    profile = instaloader.Profile.from_username(loader.context, username)

    return {
        "username": profile.username,
        "user_id": profile.userid,
        "is_private": profile.is_private,
        "is_verified": profile.is_verified,
        "followers": profile.followers,
        "following": profile.followees,
        "posts": profile.mediacount,
        "biography": profile.biography,
        "external_url": profile.external_url,
    }
