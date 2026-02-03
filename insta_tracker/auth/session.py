"""Session handling for Instaloader."""
from __future__ import annotations

from dataclasses import dataclass
from getpass import getpass
from pathlib import Path
from typing import Optional

import instaloader


@dataclass(frozen=True)
class SessionConfig:
    """Configuration for Instaloader session management."""

    session_dir: Path


def create_loader() -> instaloader.Instaloader:
    """Create a fresh Instaloader instance."""
    return instaloader.Instaloader()


def _session_file_path(config: SessionConfig, login_username: str) -> Path:
    """Return the session file path for a given login username."""
    return config.session_dir / f"{login_username}.session"


def load_session(
    loader: instaloader.Instaloader,
    config: SessionConfig,
    login_username: str,
) -> bool:
    """Load an existing session file if available.

    Returns True if a session was loaded successfully.
    """
    session_file = _session_file_path(config, login_username)
    if not session_file.exists():
        return False
    try:
        loader.load_session_from_file(login_username, str(session_file))
    except (instaloader.exceptions.BadCredentialsException, FileNotFoundError):
        return False
    return True


def login_with_prompt(
    loader: instaloader.Instaloader,
    config: SessionConfig,
    login_username: str,
) -> bool:
    """Prompt for a password and log in, saving the session file on success."""
    password = getpass(prompt=f"Password for {login_username}: ")
    try:
        loader.login(login_username, password)
    except instaloader.exceptions.BadCredentialsException:
        print("Login failed: invalid credentials.")
        return False

    config.session_dir.mkdir(parents=True, exist_ok=True)
    session_file = _session_file_path(config, login_username)
    loader.save_session_to_file(str(session_file))
    return True


def initialize_session(
    config: SessionConfig,
    login_username: Optional[str] = None,
) -> instaloader.Instaloader:
    """Initialize a loader, optionally logging in or using public mode.

    If a login username is provided, attempts to reuse a session file.
    """
    loader = create_loader()

    if not login_username:
        print("Using public mode (no login).")
        return loader

    if load_session(loader, config, login_username):
        print(f"Loaded saved session for {login_username}.")
        return loader

    print(f"No saved session found for {login_username}.")
    login_with_prompt(loader, config, login_username)
    return loader
