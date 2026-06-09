import os
import streamlit as st

from pipeline import process_story
from core.memory import story_bible_to_facts
from core.vectorstore import store_facts
from core.continuity_checker import check_continuity

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="StorySync",
    page_icon="📚",
    layout="wide"
)

# =====================================
# STYLING
# =====================================

st.markdown("""
<style>

.block-container{
    max-width:1400px;
    padding-top:1rem;
}

.hero-title{
    font-size:2.5rem;
    font-weight:800;
    color:#111827;
    margin-bottom:0;
}

.hero-subtitle{
    color:#6B7280;
    margin-bottom:1rem;
}

.stTextArea textarea{
    font-size:16px;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# SESSION STATE
# =====================================

if "story_bible" not in st.session_state:
    st.session_state.story_bible = None

if "facts" not in st.session_state:
    st.session_state.facts = []

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.markdown("# 📚 StorySync")

    st.caption(
        "AI Continuity Copilot"
    )

    uploaded_file = st.file_uploader(
        "Upload Manuscript",
        type=["txt", "pdf", "docx"]
    )

    generate_story = st.button(
        "Generate Story Bible",
        use_container_width=True
    )

# =====================================
# HERO
# =====================================

st.markdown(
    """
<div class="hero-title">
StorySync
</div>

<div class="hero-subtitle">
AI Continuity Copilot for Fiction Writers
</div>
""",
    unsafe_allow_html=True
)

# =====================================
# PROCESS STORY
# =====================================

if uploaded_file and generate_story:

    temp_file = uploaded_file.name

    with open(
        temp_file,
        "wb"
    ) as f:

        f.write(
            uploaded_file.getbuffer()
        )

    with st.spinner(
        "Building story memory..."
    ):

        try:

            story_bible = process_story(
                temp_file
            )

            facts = story_bible_to_facts(
                story_bible
            )

            if facts:

                try:

                    store_facts(
                        facts
                    )

                except Exception:
                    pass

            st.session_state.story_bible = (
                story_bible
            )

            st.session_state.facts = (
                facts
            )

            st.toast(
                "Story indexed successfully."
            )

        except Exception as e:

            st.error(
                f"Processing failed: {e}"
            )

    if os.path.exists(
        temp_file
    ):

        os.remove(
            temp_file
        )

# =====================================
# MAIN WORKSPACE
# =====================================

if st.session_state.story_bible:

    story_bible = st.session_state.story_bible
    facts = st.session_state.facts

    left, center = st.columns(
        [1.1, 2.9]
    )

    # =================================
    # STORY BIBLE
    # =================================

    with left:

        st.markdown(
            "## 📚 Story Bible"
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "Chars",
                len(
                    story_bible.get(
                        "characters",
                        []
                    )
                )
            )

        with c2:
            st.metric(
                "Locs",
                len(
                    story_bible.get(
                        "locations",
                        []
                    )
                )
            )

        with c3:
            st.metric(
                "Facts",
                len(facts)
            )

        with st.expander(
            "Characters",
            expanded=True
        ):

            for character in story_bible.get(
                "characters",
                []
            ):

                st.markdown(
                    f"**{character['name']}**"
                )

                for trait in character.get(
                    "traits",
                    []
                ):

                    st.caption(
                        f"• {trait['value']}"
                    )

        with st.expander(
            "Locations"
        ):

            for location in story_bible.get(
                "locations",
                []
            ):

                st.caption(
                    f"📍 {location['name']}"
                )

    # =================================
    # WRITER STUDIO
    # =================================

    with center:

        st.markdown(
            "## ✍️ Writer Studio"
        )

        st.markdown(
            "### Draft Scene"
        )

        scene = st.text_area(
            "",
            height=500,
            placeholder="""
Continue your manuscript here...

StorySync will automatically compare
the scene against your Story Bible.
"""
        )

        analyze = st.button(
            "Analyze Continuity",
            use_container_width=True
        )

        # =============================
        # ASSISTANT BELOW EDITOR
        # =============================

        if analyze and scene.strip():

            with st.spinner(
                "Analyzing..."
            ):

                result = check_continuity(
                    scene
                )

            analysis = result[
                "analysis"
            ]

            st.divider()

            st.markdown(
                "## 🤖 StorySync Assistant"
            )

            verdict = analysis.get(
                "verdict",
                ""
            )

            if verdict == "No Issue":

                st.success(
                    "✅ No Issues Found"
                )

            elif verdict == "Potential Continuity Issue":

                st.warning(
                    verdict
                )

            else:

                st.error(
                    verdict
                )

            tab1, tab2 = st.tabs(
                [
                    "Analysis",
                    "References"
                ]
            )

           
            with tab1:

                st.markdown(
                    "### Analysis"
                )

                st.write(
                    analysis.get(
                        "reason",
                        ""
                    )
                )

                suggestions = analysis.get(
                    "suggestions",
                    []
                )

                if suggestions:

                    st.markdown(
                        "### Suggested Fixes"
                    )

                    for suggestion in suggestions:

                        st.info(
                            suggestion
                        )

                # =========================
                # REWRITE SECTION
                # =========================

                rewrite = analysis.get(
                    "rewrite",
                    ""
                )

                if rewrite:

                    st.markdown(
                        "### ✍️ Suggested Rewrite"
                    )

                    st.text_area(
                        "",
                        value=rewrite,
                        height=180,
                        disabled=True
                    )


            with tab2:

                st.markdown(
                    "### Story References"
                )

                for fact in result.get(
                    "relevant_facts",
                    []
                ):

                    st.markdown(
                        f"• {fact}"
                    )

else:

    st.info(
        """
👈 Upload a manuscript from the sidebar
and generate a Story Bible to begin.
"""
    )