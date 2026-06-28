import random
import streamlit as st


def place_unique_skunk_tokens(num_tokens, area_name):
    """Place skunk tokens without overlap."""
    if num_tokens > 6:
        raise ValueError(f"Cannot place {num_tokens} skunks in {area_name}, max is 6.")

    positions = [1, 2, 3, 4, 5, 6]
    placements = []

    for _ in range(num_tokens):
        index = random.randint(0, len(positions) - 1)
        placements.append(positions.pop(index))

    return sorted(placements)


def setup_skunk_tokens(events, meadow, locations):
    return {
        "Events": place_unique_skunk_tokens(events, "Events"),
        "Meadow": place_unique_skunk_tokens(meadow, "Meadow"),
        "Locations": place_unique_skunk_tokens(locations, "Locations"),
    }


chapter_setups = {
    1: {"event_skunks": 0, "meadow_skunks": 2, "location_skunks": 1},
    2: {"event_skunks": 1, "meadow_skunks": 2, "location_skunks": 2},
    3: {"event_skunks": 0, "meadow_skunks": 3, "location_skunks": 2},
    4: {"event_skunks": 2, "meadow_skunks": 2, "location_skunks": 2},
    5: {"event_skunks": 1, "meadow_skunks": 2, "location_skunks": 1},
    6: {"event_skunks": 0, "meadow_skunks": 3, "location_skunks": 3},
    7: {"event_skunks": 0, "meadow_skunks": 2, "location_skunks": 0},
    8: {"event_skunks": 2, "meadow_skunks": 2, "location_skunks": 2},
    9: {"event_skunks": 1, "meadow_skunks": 3, "location_skunks": 2},
    10: {"event_skunks": 2, "meadow_skunks": 2, "location_skunks": 2},
    11: {"event_skunks": 2, "meadow_skunks": 2, "location_skunks": 2},
    12: {"event_skunks": 3, "meadow_skunks": 2, "location_skunks": 1},
    13: {"event_skunks": 0, "meadow_skunks": 2, "location_skunks": 2},
    14: {"event_skunks": 0, "meadow_skunks": 2, "location_skunks": 2},
    15: {"event_skunks": 2, "meadow_skunks": 2, "location_skunks": 2},
}

st.set_page_config(page_title="Everdell Duo Skunks", page_icon="🦨")

st.title("🦨 Everdell Duo Campaign")
st.subheader("Skunk Token Setup")

chapter = st.selectbox(
    "Select Campaign Chapter",
    list(chapter_setups.keys()),
)

if "season_index" not in st.session_state:
    st.session_state.season_index = 0

if "placements" not in st.session_state:
    st.session_state.placements = []

seasons = ["Winter", "Spring", "Summer", "Autumn"]

if st.button("🎲 Start New Campaign"):
    setup = chapter_setups[chapter]

    st.session_state.placements = [
        setup_skunk_tokens(
            setup["event_skunks"],
            setup["meadow_skunks"],
            setup["location_skunks"],
        )
        for _ in seasons
    ]

    st.session_state.season_index = 0

if st.session_state.placements:

    if st.session_state.season_index < len(seasons):

        if st.button(f"Reveal {seasons[st.session_state.season_index]}"):
            st.session_state.season_index += 1

    for i in range(st.session_state.season_index):
        season = seasons[i]
        placement = st.session_state.placements[i]

        st.divider()
        st.header(season)

        st.write(f"**Events:** {placement['Events']}")
        st.write(f"**Meadow:** {placement['Meadow']}")
        st.write(f"**Locations:** {placement['Locations']}")

    if st.session_state.season_index == len(seasons):
        st.success("Campaign complete! Start a new campaign to generate another setup.")