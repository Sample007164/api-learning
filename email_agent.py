import sys
sys.stdout.reconfigure(encoding="utf-8")

import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Tool 1
def get_lead_name(email):
    """Returns a fake lead name for an email address"""
    data = {
        "ravi@spicemart.in": "Ravi Kumar",
        "anita@kitchenstore.com": "Anita Sharma",
        "vikram@grocers.co": "Vikram Patel",
    }
    return data.get(email, "Unknown Lead")

# Tool 2
def draft_email(name):
    """Takes a name and returns a short email draft"""
    return (
        f"Hi {name},\n\n"
        f"Hope you're doing well. We just launched a new range of Darling Masala "
        f"blends and thought you'd be the right person to try them first.\n\n"
        f"Would you be open to a quick call this week?\n\n"
        f"Best,\nDarling Masala team"
    )

def run_agent(goal):
    print(f"\nGoal: {goal}")
    print("Agent thinking...")

    leads = ["ravi@spicemart.in", "anita@kitchenstore.com", "vikram@grocers.co"]

    drafts = []
    for email in leads:
        name = get_lead_name(email)
        draft = draft_email(name)
        drafts.append(f"To: {email} ({name})\n{draft}")

    model = genai.GenerativeModel("gemini-2.5-flash")
    summary = model.generate_content(
        f"You are an outreach agent. Here are the email drafts produced:\n\n"
        f"{chr(10).join(['---' + chr(10) + d for d in drafts])}\n\n"
        f"Give a 3-line summary of what was done and who was contacted."
    )

    print("\nAgent Report:")
    print(summary.text)

# Run it
run_agent("Draft intro emails to all Darling Masala leads")
