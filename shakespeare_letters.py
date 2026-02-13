"""Shakespeare Quote Letter Generator - Creates personalized letters with Shakespeare quotes"""

import os
from anthropic import Anthropic
from dotenv import load_dotenv

# Load API key
load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def get_shakespeare_quotes(topic):
    """Get 3 Shakespeare quotes on a given topic"""
    print(f"\n🎭 Finding Shakespeare quotes about '{topic}'...")

    message = client.messages.create(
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

    quotes = message.content[0].text
    print("\n" + "=" * 60)
    print("SHAKESPEARE QUOTES")
    print("=" * 60)
    print(quotes)
    print("=" * 60)

    return quotes


def write_letter(topic, archetype, quotes):
    """Write a 300-word letter incorporating the quotes"""
    print(f"\n✍️  Writing letter to '{archetype}' about '{topic}'...")

    message = client.messages.create(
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

    letter = message.content[0].text
    print("\n" + "=" * 60)
    print("YOUR LETTER")
    print("=" * 60)
    print(letter)
    print("=" * 60)

    return letter


def save_letter(topic, archetype, quotes, letter):
    """Save the letter to a file"""
    filename = f"letter_{archetype}_{topic}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Shakespeare Letter Generator\n")
        f.write(f"Topic: {topic}\n")
        f.write(f"Recipient: {archetype}\n")
        f.write(f"\n{'='*60}\n")
        f.write(f"QUOTES USED:\n")
        f.write(f"{'='*60}\n\n")
        f.write(quotes)
        f.write(f"\n\n{'='*60}\n")
        f.write(f"LETTER:\n")
        f.write(f"{'='*60}\n\n")
        f.write(letter)

    print(f"\n💾 Letter saved to: {filename}")


def main():
    print("=" * 60)
    print("🎭 SHAKESPEARE QUOTE LETTER GENERATOR 🎭")
    print("=" * 60)

    # Get inputs
    topic = input("\nEnter a topic (e.g., love, envy, courage, ambition): ").strip()
    archetype = input(
        "Enter recipient type (e.g., lover, wife, friend, employee): "
    ).strip()

    if not topic or not archetype:
        print("❌ Please provide both topic and archetype!")
        return

    # Generate quotes
    quotes = get_shakespeare_quotes(topic)

    # Write letter
    letter = write_letter(topic, archetype, quotes)

    # Save to file
    save_option = input("\n💾 Save this letter to a file? (yes/no): ").strip().lower()
    if save_option in ["yes", "y"]:
        save_letter(topic, archetype, quotes, letter)

    print("\n✨ Done! Create another? Just run the program again.\n")


if __name__ == "__main__":
    main()
