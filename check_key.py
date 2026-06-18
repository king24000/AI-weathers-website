from dotenv import load_dotenv
import os

load_dotenv()

key = os.getenv('DEEPSEEK_API_KEY')
print(f"DEEPSEEK_API_KEY value: '{key}'")
print(f"Key is None: {key is None}")
print(f"Key starts with sk-: {key.startswith('sk-') if key else 'N/A'}")

# Check if the quotes are being included
if key and key.startswith('"'):
    print("WARNING: Key has quotes embedded in it!")
    print(f"Raw key repr: {repr(key)}")
