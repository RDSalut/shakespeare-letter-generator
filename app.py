"""Shakespeare Quote Letter Generator - Streamlit Web App"""

import streamlit as st
import os
from anthropic import Anthropic
from dotenv import load_dotenv

# Load API key
load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# Page config
st.set_page_config(
    page_title="Shakespeare Letter Generator", page_icon="🎭", layout="centered"
)

# Title and description
st.title("🎭 Shakespeare Letter Generator")
st.markdown(
    """
Transform your thoughts into eloquent letters adorned with the Bard's timeless wisdom.
Choose a theme and recipient, and let Shakespeare's words guide your message.
"""
)

st.divider()

# Input section
col1, col2 = st.columns(2)

with col1:
    topic = st.text_input(
        "Topic/Theme",
        placeholder="e.g., love, courage, ambition, friendship",
        help="What should the letter be about?",
    )

with col2:
    archetype = st.text_input(
        "Recipient Type",
        placeholder="e.g., lover, friend, colleague, mentor",
        help="Who is this letter for?",
    )

# Generate button
if st.button("✨ Generate Letter", type="primary", use_container_width=True):
    if not topic or not archetype:
        st.error("⚠️ Please provide both a topic and recipient type!")
    else:
        # Step 1: Get quotes
        with st.spinner(f"🎭 Finding Shakespeare quotes about '{topic}'..."):
            try:
                quote_message = client.messages.create(
                    model="claude-sonnet-4-5-20250929",
                    max_tokens=1024,
                    messages=[
                        {
                            "role": "user",
                            "content": f"""Find 3 authentic Shakespeare quotes about {topic}. 
                            
Format each quote exactly like this:
1. "Quote text here" - Play Name, Act.Scene

Be accurate with the quotes and citations.""",
                        }
                    ],
                )
                quotes = quote_message.content[0].text

                # Display quotes
                st.success("✓ Quotes found!")
                with st.expander("📜 Shakespeare Quotes Used", expanded=True):
                    st.markdown(quotes)

            except Exception as e:
                st.error(f"Error getting quotes: {str(e)}")
                st.stop()

        # Step 2: Write letter
        with st.spinner(f"✍️ Writing letter to '{archetype}' about '{topic}'..."):
            try:
                letter_message = client.messages.create(
                    model="claude-sonnet-4-5-20250929",
                    max_tokens=2048,
                    messages=[
                        {
                            "role": "user",
                            "content": f"""Write a heartfelt 300-word letter to a {archetype} about {topic}.

Incorporate these Shakespeare quotes naturally into the letter:

{quotes}

The letter should:
- Be exactly 300 words (±10 words is fine)
- Feel personal and sincere
- Weave the quotes seamlessly into the narrative
- Match the tone appropriate for a {archetype}
- Start with a greeting and end with a closing

Write the complete letter now.""",
                        }
                    ],
                )
                letter = letter_message.content[0].text

                # Display letter
                st.success("✓ Letter complete!")
                st.divider()
                st.subheader("📨 Your Letter")
                st.markdown(letter)

                # Download button
                st.divider()
                letter_text = f"""Shakespeare Letter Generator
Topic: {topic}
Recipient: {archetype}

{'='*60}
QUOTES USED:
{'='*60}

{quotes}

{'='*60}
LETTER:
{'='*60}

{letter}
"""
                st.download_button(
                    label="📥 Download Letter",
                    data=letter_text,
                    file_name=f"shakespeare_letter_{archetype}_{topic}.txt",
                    mime="text/plain",
                )

            except Exception as e:
                st.error(f"Error generating letter: {str(e)}")

# Footer
st.divider()
st.caption("Powered by Claude AI • Created with Streamlit")
