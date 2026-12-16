import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

API_KEY = os.getenv("HINDSIGHT_API_KEY")
BASE_URL = os.getenv("HINDSIGHT_BASE_URL")

if not API_KEY:
    raise ValueError("HINDSIGHT_API_KEY missing. Check your .env file.")

client = Hindsight(
    base_url=BASE_URL,
    api_key=API_KEY
)

BANK_ID = "threattrail-demo"

try:
    # Create our project's memory bank
    try:
        bank = client.create_bank(
            bank_id=BANK_ID,
            name="ThreatTrail AI",
            background="Memory for a defensive cybersecurity incident analysis assistant."
        )
        print("Memory bank created:", bank.bank_id)
    except Exception as e:
        print("Bank creation message:", e)

    # Store a sample incident
    client.retain(
        bank_id=BANK_ID,
        content=(
            "Demo incident INC-001: Multiple failed login alerts were "
            "reported for a test account. The analyst reviewed the account "
            "activity and recommended enabling multi-factor authentication."
        )
    )

    print("\nIncident stored in Hindsight!")

    # Recall the incident
    result = client.recall(
        bank_id=BANK_ID,
        query="Have we seen a failed login incident before? What was the recommendation?"
    )

    print("\n--- HINDSIGHT MEMORY RESULTS ---")

    for memory in result.results:
        print(memory.text)

    print("\nThreatTrail memory test completed!")

finally:
    client.close()