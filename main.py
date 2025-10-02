from django.db.models import DO_NOTHING

import init_django_orm  # noqa: F401
import json

from db.models import Race, Skill, Player, Guild


def main() -> None:
    with open("players.json") as players_file:
        players = json.load(players_file)

    for player_name, player_data in players.items():
        player = Player.objects.get_or_create(
            nickname=player_name,
            email=player_data["email"],
            bio=player_data["bio"],
            race=Race.objects.get_or_create(
                name=player_data["race"]["name"],
                description=player_data["race"]["description"],
            )[0],
            guild=(
                Guild.objects.get_or_create(
                    name=player_data["guild"]["name"],
                    description=player_data["guild"]["description"],
                )[0]
                if player_data.get("guild")
                else None
            ),
        )[0]
        if "skills" in player_data["race"]:
            for skill_data in player_data["race"]["skills"]:
                Skill.objects.get_or_create(
                    name=skill_data["name"],
                    bonus=skill_data["bonus"],
                    race=player.race,
                )


if __name__ == "__main__":
    main()
