from datetime import datetime

from aiogram.utils.formatting import Bold, Text

from schemas.user import Profile


def format_profile(profile: Profile) -> Text:
    timestamp = profile.get("created_at")
    formatted_date = "Unknown"
    if timestamp:
        try:
            formatted_date = datetime.fromisoformat(timestamp).strftime("%B %d, %Y")
        except ValueError:
            formatted_date = str(timestamp)

    return Text(
        Bold("👤 Your Nexus Profile"),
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
