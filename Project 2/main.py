import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("sk-...NMsA"))


def build_prompt(product_name, product_description, platform, tone):
    """
    Dynamically creates a prompt based on user inputs.
    """

    platform_instructions = {
        "linkedin": """
Write a professional and engaging LinkedIn marketing post.
Keep it polished, business-friendly, and value-driven.
Use 2-3 short paragraphs and end with a soft CTA.
""",
        "instagram": """
Write an Instagram caption that is catchy, short, and engaging.
Use emojis where appropriate.
Keep it scroll-stopping and include relevant hashtags at the end.
""",
        "email": """
Write a marketing email copy with:
1. Subject line
2. Greeting
3. Persuasive body
4. Strong call-to-action
Make it polished and conversion-focused.
"""
    }

    tone_instructions = {
        "professional": "Use a formal, polished, and trustworthy tone.",
        "casual": "Use a friendly, relaxed, and conversational tone.",
        "luxury": "Use premium, elegant, and high-end brand language.",
        "friendly": "Use warm, approachable, and cheerful language.",
        "persuasive": "Use convincing, benefit-driven, and action-oriented language."
    }

    platform_key = platform.lower()
    tone_key = tone.lower()

    platform_text = platform_instructions.get(
        platform_key,
        "Write compelling marketing copy suitable for the selected platform."
    )

    tone_text = tone_instructions.get(
        tone_key,
        "Use a clear and engaging tone."
    )

    prompt = f"""
You are an expert marketing copywriter.

Your task is to generate platform-specific promotional copy for a product.

Product Name: {product_name}
Product Description: {product_description}
Target Platform: {platform}
Desired Tone: {tone}

Platform Instructions:
{platform_text}

Tone Instructions:
{tone_text}

Requirements:
- Highlight the product's main value and appeal.
- Make the copy persuasive and audience-friendly.
- Avoid robotic wording.
- Keep the writing tailored specifically for the platform.
- Make it polished, natural, and professional.

Now generate the final copy.
"""
    return prompt.strip()


def generate_copy(product_name, product_description, platform, tone,
                  temperature=0.8, top_p=0.9):
    """
    Calls the OpenAI model to generate marketing copy.
    """
    prompt = build_prompt(product_name, product_description, platform, tone)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=temperature,
        top_p=top_p,
        messages=[
            {
                "role": "system",
                "content": "You are a world-class marketing copywriter skilled in brand messaging, advertising, and platform-specific content creation."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


def main():
    print("=" * 60)
    print(" Automated Copywriting & Tone Transformer ")
    print("=" * 60)

    # User Inputs
    product_name = input("Enter Product Name: ").strip()
    product_description = input("Enter Product Description: ").strip()
    platform = input("Enter Platform (LinkedIn / Instagram / Email): ").strip()
    tone = input("Enter Tone (Professional / Casual / Luxury / Friendly / Persuasive): ").strip()

    # Inference Parameters
    try:
        temperature = float(input("Enter Temperature (e.g. 0.7): ").strip() or 0.7)
        top_p = float(input("Enter Top_P (e.g. 0.9): ").strip() or 0.9)
    except ValueError:
        print("Invalid temperature/top_p value. Using defaults.")
        temperature = 0.7
        top_p = 0.9

    print("\nGenerating marketing copy...\n")

    try:
        output = generate_copy(
            product_name=product_name,
            product_description=product_description,
            platform=platform,
            tone=tone,
            temperature=temperature,
            top_p=top_p
        )

        print("=" * 60)
        print(" GENERATED COPY ")
        print("=" * 60)
        print(output)
        print("=" * 60)

    except Exception as e:
        print("Error generating copy:", str(e))


if __name__ == "__main__":
    main()