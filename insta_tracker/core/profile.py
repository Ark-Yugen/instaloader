"""Profile formatting utilities."""
from __future__ import annotations

from typing import Dict, Any


def format_profile_summary(profile: Dict[str, Any]) -> str:
    """Format a profile summary for console output."""
    lines = [
        "Profile Summary",
        "=" * 16,
        f"Username: {profile['username']}",
        f"User ID: {profile['user_id']}",
        f"Private: {'Yes' if profile['is_private'] else 'No'}",
        f"Verified: {'Yes' if profile['is_verified'] else 'No'}",
        f"Followers: {profile['followers']}",
        f"Following: {profile['following']}",
        f"Posts: {profile['posts']}",
        f"Biography: {profile['biography'] or 'N/A'}",
        f"External URL: {profile['external_url'] or 'N/A'}",
    ]
    return "\n".join(lines)


def print_profile_summary(profile: Dict[str, Any]) -> None:
    """Print a formatted profile summary to the console."""
    print(format_profile_summary(profile))
