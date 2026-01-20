# Bulk SMS Sender

Send SMS blasts to a list of phone numbers using Twilio.

## Setup

```bash
pip install -r requirements.txt
```

Set your Twilio credentials as environment variables:

```bash
export TWILIO_ACCOUNT_SID="your_sid"
export TWILIO_AUTH_TOKEN="your_token"
export TWILIO_PHONE_NUMBER="+1234567890"
```

## Usage

1. Add phone numbers to your CSV (one per row, column named `phone`)
2. Edit `config.json` to set your message and CSV path
3. Run: `python send_sms.py`

