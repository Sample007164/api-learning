import sys
sys.stdout.reconfigure(encoding="utf-8")

import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Tool 1
def get_campaign_acos(campaign_name):
    """Returns fake ACOS data for a campaign"""
    data = {
        "kulambu": 12,
        "pepper": 45,
        "coriander": 89
    }
    return data.get(campaign_name, "Campaign not found")

# Tool 2
def should_pause(acos):
    """Returns whether a campaign should be paused"""
    if acos > 80:
        return "PAUSE"
    return "KEEP RUNNING"

def run_agent(goal):
    print(f"\nGoal: {goal}")
    print("Agent thinking...")

    # Check all campaigns
    results = []
    for campaign in ["kulambu", "pepper", "coriander"]:
        acos = get_campaign_acos(campaign)
        decision = should_pause(acos)
        results.append(f"{campaign}: ACOS {acos}% → {decision}")

    # Give results to LLM to summarize
    model = genai.GenerativeModel("gemini-2.5-flash")
    summary = model.generate_content(
        f"You are an Amazon Ads agent. Here are campaign results:\n"
        f"{chr(10).join(results)}\n\n"
        f"Give a 3-line summary of what action was taken and why."
    )

    print("\nAgent Report:")
    print(summary.text)

# Run it
run_agent("Check all Darling Masala campaigns and pause bad ones")
