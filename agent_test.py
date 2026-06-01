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

# Check all campaigns
campaigns = ["kulambu", "pepper", "coriander"]

for campaign in campaigns:
    acos = get_campaign_acos(campaign)
    decision = should_pause(acos)
    print(f"{campaign}: ACOS {acos}% → {decision}")
