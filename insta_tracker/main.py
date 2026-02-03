"""Entry point for the Instagram tracking CLI."""
from __future__ import annotations

from pathlib import Path

import instaloader

from insta_tracker.auth.session import SessionConfig, initialize_session
from insta_tracker.core.profile import print_profile_summary
from insta_tracker.core.resolver import resolve_profile
from insta_tracker.storage.manager import ensure_user_directory, save_profile_json

DATA_DIR = Path(__file__).resolve().parent / "data"
SESSIONS_DIR = DATA_DIR / "sessions"
USER_DATA_DIR = DATA_DIR


def prompt_login_choice() -> str:
    """Prompt the user to choose login or public mode."""
    print("Session Options")
    print("1) Login with existing session or credentials")
    print("2) Public mode (no login)")
    choice = input("Select an option (1-2): ").strip()
    return choice


def prompt_username() -> str:
    """Prompt for the target Instagram username."""
    while True:
        username = input("Enter the Instagram username to track: ").strip()
        if username:
            return username
        print("Username cannot be empty.")


def build_profile(loader: instaloader.Instaloader, username: str) -> dict:
    """Resolve and return profile data, handling errors gracefully."""
    try:
        return resolve_profile(loader, username)
    except instaloader.exceptions.ProfileNotExistsException:
        raise ValueError("Profile not found.")
    except instaloader.exceptions.ConnectionException:
        raise ValueError("Network error while contacting Instagram.")
    except instaloader.exceptions.PrivateProfileNotFollowedException:
        raise ValueError("Profile is private and not accessible.")


def show_menu() -> None:
    """Display the action menu."""
    print("\nAvailable Actions")
    print("1) View profile details")
    print("2) Download profile picture (placeholder)")
    print("3) Download posts (placeholder)")
    print("4) Download stories (placeholder)")
    print("5) Exit")


def handle_menu(profile: dict) -> None:
    """Handle menu selections without implementing downloads."""
    while True:
        show_menu()
        choice = input("Select an action (1-5): ").strip()
        if choice == "1":
            print_profile_summary(profile)
        elif choice == "2":
            print("Download profile picture: coming soon.")
        elif choice == "3":
            print("Download posts: coming soon.")
        elif choice == "4":
            print("Download stories: coming soon.")
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please select 1-5.")


def main() -> None:
    """Run the interactive CLI."""
    print("Instagram Tracker - Phase 1")

    login_choice = prompt_login_choice()
    login_username = None

    if login_choice == "1":
        login_username = input("Enter your Instagram login username: ").strip()
        if not login_username:
            print("No login username provided; using public mode.")
            login_username = None
    elif login_choice != "2":
        print("Invalid selection; using public mode by default.")

    loader = initialize_session(SessionConfig(SESSIONS_DIR), login_username)

    target_username = prompt_username()
    try:
        profile = build_profile(loader, target_username)
    except ValueError as exc:
        print(str(exc))
        return

    print_profile_summary(profile)

    user_dir = ensure_user_directory(USER_DATA_DIR, profile["user_id"])
    profile_path = save_profile_json(user_dir, profile)
    print(f"Profile saved to {profile_path}")

    handle_menu(profile)


if __name__ == "__main__":
    main()
