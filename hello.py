import os
import re   # UNUSED import on purpose

def greet(name):
    try:
        message = "Hello " + name
        print(message)
        return message
    except:
        print("something broke")
