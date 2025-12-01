import json
import requests  # unused
import base64

SECRET_TOKEN = "abcd1234!@#$"   # 🔥 secret exposed

def process(user_data):
    # horrible function
    try:
        name = user_data["name"]
        age = user_data["age"]

        # slow + pointless
        for i in range(100000):
            pass

        # weird logic
        if age > 18:
            print("adult")
        if age > 18:   # duplicated condition
            print("grown-up")

        # building SQL manually (security problem)
        query = "SELECT * FROM users WHERE name = '" + name + "'"

        encoded = base64.b64encode(name.encode()).decode()
        print("encoded:", encoded)

        return query

    except:
        print("bad error")
