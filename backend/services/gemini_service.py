from google import genai
import os
from dotenv import load_dotenv

# ==============================
# 🔐 LOAD ENV VARIABLES
# ==============================
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ==============================
# 🤖 AVAILABLE MODELS (UNCHANGED)
# ==============================
MODELS = [
    "gemini-2.5-flash",   # ✅ primary (keep as is)
    "gemini-2.5-pro",     # ✅ fallback
]

# ==============================
# 🧠 CHAT MEMORY (SIMPLE GLOBAL)
# ==============================
chat_history = []

# ==============================
# 🧠 SYSTEM PROMPT (IMPROVED)
# ==============================
SYSTEM_PROMPT = """
You are an intelligent Home Buying Assistant AI.

You help users with:
- Home buying
- Renting vs buying
- Mortgage and loans
- Credit score
- Loan documents
- Property guidance

Guidelines:
- Understand short queries like "rent", "loan", "income"
- Never reject user abruptly
- If query is slightly unrelated, connect it to home buying context
- Give helpful, practical answers
- Keep answers clear and structured
- Use bullet points when useful

Examples:

User: Rent
→ Explain renting vs buying

User: Proof of income
→ Explain documents needed for loan

User: Loan document
→ List required documents

Tone:
Friendly, expert, helpful
"""

# ==============================
# 🤖 AI CHAT FUNCTION (UPGRADED)
# ==============================
def chat_with_ai(user_message):
    global chat_history

    try:
        # ✅ Clean input
        user_message = user_message.strip()

        # 🔥 Handle very short queries
        if len(user_message.split()) <= 2:
            user_message = f"Explain clearly about {user_message} in home buying context"

        # 🧠 Add user message to history
        chat_history.append(f"User: {user_message}")

        # 🧠 Keep last 6 messages (memory control)
        history_text = "\n".join(chat_history[-6:])

        # 🧠 Build final prompt
        full_prompt = f"{SYSTEM_PROMPT}\n\n{history_text}"

        # ==============================
        # 🔁 TRY MODELS
        # ==============================
        for model_name in MODELS:
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=full_prompt
                )

                reply = None

                # ✅ METHOD 1 (Primary)
                if hasattr(response, "text") and response.text:
                    reply = response.text.strip()

                # ✅ METHOD 2 (Fallback)
                elif hasattr(response, "candidates") and response.candidates:
                    parts = response.candidates[0].content.parts
                    text = ""
                    for part in parts:
                        if hasattr(part, "text") and part.text:
                            text += part.text
                    if text:
                        reply = text.strip()

                # ❌ If no response
                if not reply:
                    reply = "Sorry, I couldn't understand that. Please try again."

                # 🧠 Save AI reply
                chat_history.append(f"AI: {reply}")

                return reply

            except Exception as e:
                print(f"GEMINI ERROR ({model_name}):", str(e))
                continue

        return "AI service unavailable. Please try again later."

    except Exception as e:
        print("CHAT ERROR:", str(e))
        return "Something went wrong. Please try again."