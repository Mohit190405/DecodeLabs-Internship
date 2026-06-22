import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def read_code_file(file_path):
    """
    Reads the raw code file as a string.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def detect_language(file_path):
    """
    Detect language based on file extension.
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".py":
        return "python"
    elif ext == ".js":
        return "javascript"
    elif ext == ".java":
        return "java"
    else:
        return "text"


def build_prompt(code_content, language):
    """
    Creates a structured prompt that forces the model
    to return a bug report, explanation, and optimized code.
    """
    prompt = f"""
```{language}
You are an expert senior software engineer and code reviewer.

Analyze the following {language} code very carefully.

Your response MUST follow this exact markdown structure:

# Bug Report
- List all bugs, logic errors, runtime risks, bad practices, and possible improvements.
- Mention severity if relevant.

# Plain Language Explanation
- Explain what the code is doing in simple beginner-friendly language.

# Optimized Code
- Return a corrected and improved version of the code.
- Use proper formatting, best practices, and error handling where needed.
- Output the code inside a fenced markdown code block with the correct language tag.

Code to review:
```{language}
{code_content}