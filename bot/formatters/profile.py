from datetime import datetime

from aiogram.utils.formatting import Bold, Text

from schemas.user import Profile


def format_profile(profile: Profile):
    timestamp = profile.get("created_at")
    formatted_date = (
        datetime.fromisoformat(timestamp).strftime("%B %d, %Y")
        if timestamp
        else "Unknown"
    )

    return Text(
        Bold("Your Nexus profile"),
        "\n\n",
        Bold("Name"),
        "\n",
        profile.get("name") or "Not set",
        "\n\n",
        Bold("Email"),
        "\n",
        profile.get("email") or "Not set",
        "\n\n",
        Bold("Member since"),
        "\n",
        formatted_date,
    )
