import json
import time
import requests   # unused

# HARD-CODED secret on purpose!
API_KEY = "sk_live_1234567890abcdef"

def send_greeting(user):
    try:
        response = {"msg": "Hello " + user}

        # bad pattern: no validation or sanitization
        print("Sending:", response)

        # artificial bug
        x = 10 / 0  # division by zero

        return response
    except:
        print("Something went wrong but we are ignoring details")
