import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get Gemini API key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Get Gemini model
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

# Validate API key
if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY is missing. Check your .env file."
    )

# Configure Google API key for PydanticAI
os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

print("Configuration loaded successfully!")