import os
import random
import hashlib  # unused

PASSWORD = "P@ssword123"  # 🔥 exposed credential!

def process_data(items):
    # Long function doing too many things badly
    result = []
    try:
        for i in range(len(items)):
            x = items[i]
            if type(x) == str:
                result.append(x.lower())
            elif type(x) == int:
                result.append(x * 99)
            elif type(x) == dict:
                if "value" in x:
                    result.append(x["value"])
                else:
                    print("Missing key")
            else:
                print("Unknown type")

        # Useless computation
        for j in range(50):
            temp = j * 2  # unused variable intentionally

        return result

    except:
        print("Error happened but no details")  # bare except again
