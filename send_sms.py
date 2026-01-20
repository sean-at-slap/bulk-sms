#!/usr/bin/env python3
"""
Bulk SMS sender using Twilio.
Reads phone numbers from a CSV and sends the configured message to each.
"""

import csv
import json
import os
from twilio.rest import Client


def load_config(config_path="config.json"):
    """Load configuration from JSON file."""
    with open(config_path, "r") as f:
        return json.load(f)


def load_phone_numbers(csv_path):
    """Load phone numbers from CSV file."""
    numbers = []
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            phone = row.get("phone") or row.get("phone_number") or row.get("number")
            if phone:
                numbers.append(phone.strip())
    return numbers


def send_sms(client, from_number, to_number, message):
    """Send a single SMS message."""
    try:
        msg = client.messages.create(
            body=message,
            from_=from_number,
            to=to_number
        )
        print(f"✓ Sent to {to_number} (SID: {msg.sid})")
        return True
    except Exception as e:
        print(f"✗ Failed to send to {to_number}: {e}")
        return False


def main():
    # Load config
    config = load_config()
    
    # Get Twilio credentials from environment or config
    account_sid = os.environ.get("TWILIO_ACCOUNT_SID") or config.get("twilio_account_sid")
    auth_token = os.environ.get("TWILIO_AUTH_TOKEN") or config.get("twilio_auth_token")
    from_number = os.environ.get("TWILIO_PHONE_NUMBER") or config.get("twilio_phone_number")
    
    if not all([account_sid, auth_token, from_number]):
        print("Error: Missing Twilio credentials.")
        print("Set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, and TWILIO_PHONE_NUMBER")
        print("as environment variables or in config.json")
        return
    
    # Load numbers and message
    csv_path = config.get("csv_path", "numbers.csv")
    message = config.get("message", "")
    
    if not message:
        print("Error: No message configured in config.json")
        return
    
    numbers = load_phone_numbers(csv_path)
    if not numbers:
        print(f"Error: No phone numbers found in {csv_path}")
        return
    
    print(f"Sending message to {len(numbers)} recipients...")
    print(f"Message: {message[:50]}{'...' if len(message) > 50 else ''}")
    print("-" * 40)
    
    # Initialize Twilio client
    client = Client(account_sid, auth_token)
    
    # Send messages
    success = 0
    failed = 0
    for number in numbers:
        if send_sms(client, from_number, number, message):
            success += 1
        else:
            failed += 1
    
    print("-" * 40)
    print(f"Done! Sent: {success}, Failed: {failed}")


if __name__ == "__main__":
    main()

