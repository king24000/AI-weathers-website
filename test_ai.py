
import os
from openai import OpenAI
import json
from dotenv import load_dotenv

# Load env variables
load_dotenv()

def test_deepseek_prediction():
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        print("ERROR: DEEPSEEK_API_KEY is missing!")
        return

    client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")
    
    city = "London"
    history_summary = ["2026-04-07: 20°C, Clear", "2026-04-08: 18°C, Clouds"]
    count = 3
    
    prompt = f"""
    Task: Predict the weather for {city} for the next {count} days. 
    Context: The first 7 days of this month followed this trend: {', '.join(history_summary)}.
    
    Requirements:
    - Start predictions from tomorrow.
    - Return ONLY a JSON list (no wrapper object) where each item is:
    {{ "date": "YYYY-MM-DD", "temp_max": int, "temp_min": int, "condition": "Clear|Clouds|Rain|Snow|Thunderstorm", "desc": "description", "wind": float }}
    - Ensure the 'condition' exactly matches one of the 5 options.
    """

    print("Sending request to DeepSeek...")
    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "You are a professional weather forecasting service. Return only a clean JSON list."},
                {"role": "user", "content": prompt}
            ],
            timeout=30
        )
        content = response.choices[0].message.content
        print("Raw Content from AI:")
        print(content)
        
        # Test our cleaning logic
        print("\nTesting cleaning logic...")
        test_content = content.strip()
        if '[' in test_content and ']' in test_content:
            test_content = test_content[test_content.find('['):test_content.rfind(']')+1]
        
        try:
            data = json.loads(test_content)
            print("Successfully parsed JSON!")
            print(f"Number of predicted days: {len(data)}")
        except Exception as e:
            print(f"PARSING FAILED: {e}")

    except Exception as e:
        print(f"API CALL FAILED: {e}")

if __name__ == "__main__":
    test_deepseek_prediction()
