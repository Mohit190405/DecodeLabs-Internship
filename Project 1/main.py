import os
from dotenv import load_dotenv
from openai import OpenAI

# Load API key from .env file
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# Create OpenAI client
client = OpenAI(api_key=api_key)

# In-memory conversation history
conversation_history = [
    {
        "role": "system",
        "content": "You are a helpful, friendly, and intelligent AI chatbot. Keep responses clear and useful."
    }
]

def chat_with_memory(user_input):
    """
    Takes user input, appends it to conversation history,
    sends full history to model, stores assistant reply,
    and returns the response.
    """

    # Add user message to memory
    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    # Send full conversation history to model
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=conversation_history,
        temperature=0.7
    )

    # Extract assistant reply
    assistant_reply = response.choices[0].message.content

    # Add assistant response to memory
    conversation_history.append({
        "role": "assistant",
        "content": assistant_reply
    })

    return assistant_reply


def main():
    print("=" * 60)
    print("      Custom AI Chatbot with Memory")
    print(" Type 'exit' to quit the chatbot.")
    print("=" * 60)

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("\nBot: Goodbye! Chat session ended.")
            break

        try:
            reply = chat_with_memory(user_input)
            print(f"\nBot: {reply}")

        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()