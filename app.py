import streamlit as st

from grammar_corrector import correct_sentence
from grammar_rules import check_grammar
from spell_checker import check_spelling
from pos_tagger import get_pos_tags
from highlighter import highlight_changes
from paraphrase import paraphrase
from summarizer import summarize


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Mini Writing Assistant",
    page_icon="✍️",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("✍️ Mini Writing Assistant")

st.write(
    "A lightweight NLP writing assistant for grammar correction, "
    "spelling detection, paraphrasing and summarization."
)


st.divider()


# =========================================================
# INPUT
# =========================================================

text = st.text_area(
    "Enter your text:",
    height=220,
    placeholder=(
        "Example: He go to school everyday. "
        "I am a studnt and I like computer science."
    )
)


# =========================================================
# ANALYZE BUTTON
# =========================================================

if st.button(
    "Analyze Text",
    type="primary"
):

    if not text.strip():

        st.warning(
            "Please enter some text first."
        )

    else:

        # =================================================
        # 1. SPELL CHECK
        # =================================================

        st.header("1. Spelling Analysis")

        spelling_errors = check_spelling(text)

        if spelling_errors:

            for error in spelling_errors:

                suggestion = error["suggestion"]

                if suggestion:

                    st.warning(
                        f"❌ **{error['word']}** → "
                        f"Suggested: **{suggestion}** "
                        f"(Edit distance: {error['distance']})"
                    )

                else:

                    st.warning(
                        f"❌ **{error['word']}** "
                        f"(No reliable suggestion)"
                    )

        else:

            st.success(
                "✅ No spelling errors detected."
            )


        # =================================================
        # 2. RULE-BASED GRAMMAR CHECK
        # =================================================

        st.header("2. Rule-Based Grammar Analysis")

        grammar_results = check_grammar(text)

        found_issue = False


        if grammar_results["repeated_words"]:

            found_issue = True

            st.warning(
                "Repeated words: "
                + ", ".join(
                    grammar_results["repeated_words"]
                )
            )


        if grammar_results["subject_verb"]:

            found_issue = True

            for issue in grammar_results["subject_verb"]:

                st.warning(
                    f"Subject-verb issue: "
                    f"**{issue['original']}** → "
                    f"**{issue['correction']}**"
                )


        if grammar_results["articles"]:

            found_issue = True

            for issue in grammar_results["articles"]:

                st.warning(
                    f"Article issue: "
                    f"**{issue['original']}** → "
                    f"**{issue['correction']}**"
                )


        if grammar_results["punctuation"]:

            found_issue = True

            st.warning(
                "Possible punctuation issue detected."
            )


        if not found_issue:

            st.success(
                "✅ No rule-based grammar problems detected."
            )


        # =================================================
        # 3. POS TAGGING
        # =================================================

        st.header("3. Part-of-Speech Tags")

        pos_tags = get_pos_tags(text)

        pos_table = []

        for word, tag in pos_tags:

            pos_table.append(
                {
                    "Word": word,
                    "POS Tag": tag
                }
            )

        st.dataframe(
            pos_table,
            use_container_width=True,
            hide_index=True
        )


        # =================================================
        # 4. T5 GRAMMAR CORRECTION
        # =================================================

        st.header("4. Grammar Correction")

        with st.spinner(
            "Correcting grammar..."
        ):

            corrected = correct_sentence(text)

        st.success(
            "Grammar correction completed."
        )

        st.write(
            corrected
        )


        # =================================================
        # 5. HIGHLIGHT CHANGES
        # =================================================

        st.header("5. Changed Words / Phrases")

        highlighted = highlight_changes(
            text,
            corrected
        )

        st.markdown(
            highlighted
        )

        st.caption(
            "Bold text indicates words or phrases changed "
            "by the correction model."
        )


        # =================================================
        # 6. PARAPHRASING
        # =================================================

        st.header("6. Paraphrased Version")

        with st.spinner(
            "Generating paraphrase..."
        ):

            paraphrased = paraphrase(
                corrected
            )

        st.write(
            paraphrased
        )


        # =================================================
        # 7. SUMMARIZATION
        # =================================================

        st.header("7. Short Summary")

        if len(corrected.split()) < 40:

            st.info(
                "The input is very short, so summarization "
                "is not necessary."
            )

            st.write(
                corrected
            )

        else:

            with st.spinner(
                "Generating summary..."
            ):

                summary = summarize(
                    corrected
                )

            st.write(
                summary
            )


        # =================================================
        # FINAL MESSAGE
        # =================================================

        st.divider()

        st.success(
            "Analysis completed successfully."
        )