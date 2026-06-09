def merge_extractions(results):

    merged = {
        "characters": [],
        "locations": [],
        "events": []
    }

    character_map = {}
    location_map = {}
    event_set = set()

    for result in results:

        # =====================
        # CHARACTERS
        # =====================

        for character in result.get("characters", []):

            name = character["name"].strip()

            key = name.lower()

            if key not in character_map:

                character_map[key] = {
                    "name": name,
                    "traits": [],
                    "physical": [],
                    "_trait_set": set(),
                    "_physical_set": set()
                }

            existing = character_map[key]

            # TRAITS

            for trait in character.get("traits", []):

                trait_key = trait["value"].lower()

                if trait_key not in existing["_trait_set"]:

                    existing["_trait_set"].add(
                        trait_key
                    )

                    existing["traits"].append(
                        trait
                    )

            # PHYSICAL

            for physical in character.get(
                "physical",
                []
            ):

                physical_key = physical[
                    "value"
                ].lower()

                if physical_key not in existing[
                    "_physical_set"
                ]:

                    existing[
                        "_physical_set"
                    ].add(
                        physical_key
                    )

                    existing[
                        "physical"
                    ].append(
                        physical
                    )

        # =====================
        # LOCATIONS
        # =====================

        for location in result.get(
            "locations",
            []
        ):

            key = location[
                "name"
            ].lower()

            if key not in location_map:

                location_map[key] = location

        # =====================
        # EVENTS
        # =====================

        for event in result.get(
            "events",
            []
        ):

            key = event[
                "description"
            ].lower()

            if key not in event_set:

                event_set.add(key)

                merged["events"].append(
                    event
                )

    # Cleanup helper sets

    final_characters = []

    for character in character_map.values():

        character.pop(
            "_trait_set",
            None
        )

        character.pop(
            "_physical_set",
            None
        )

        final_characters.append(
            character
        )

    merged["characters"] = (
        final_characters
    )

    merged["locations"] = list(
        location_map.values()
    )

    return merged