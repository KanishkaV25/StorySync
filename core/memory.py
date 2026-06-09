def story_bible_to_facts(story_bible):

    facts = []
    fact_set = set()

    # =====================
    # HELPER
    # =====================

    def add_fact(fact):

        fact = fact.strip()

        # Normalize punctuation
        fact = fact.rstrip(".")

        if not fact:
            return

        key = fact.lower()

        if key not in fact_set:

            fact_set.add(key)

            facts.append(fact + ".")

    # =====================
    # CHARACTERS
    # =====================

    for character in story_bible.get(
        "characters",
        []
    ):

        name = character["name"]

        # Traits

        for trait in character.get(
            "traits",
            []
        ):

            add_fact(
                f"{name} is {trait['value']}"
            )

        # Physical Descriptions

        for physical in character.get(
            "physical",
            []
        ):

            add_fact(
                f"{name} has {physical['value']}"
            )

    # =====================
    # LOCATIONS
    # =====================

    for location in story_bible.get(
        "locations",
        []
    ):

        add_fact(
            f"{location['name']} is a location in the story"
        )

    # =====================
    # EVENTS SKIPPED FOR MVP
    # =====================
    #
    # Events create too much noise:
    #
    # - Hagrid arrived one night
    # - Hagrid told Harry he was famous
    # - Hagrid tells Harry he is famous
    #
    # We'll add event memory later.
    #

    return facts