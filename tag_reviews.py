import os, json, time
import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

df = pd.read_csv("reviews.csv")
numbered = "\n".join(f"{i}. {r}" for i, r in enumerate(df["review"]))

prompt = f"""Tag each customer review of a moisturizer.
For each review return:
- id (the number given)
- theme: one of hydration, texture, results_speed, skin_reaction, price, quantity, packaging, delivery, other
- sentiment: positive, negative or mixed

Return a JSON list only.

Reviews:
{numbered}
"""

response = None
for attempt in range(5):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        break
    except errors.ServerError:
        wait = 5 * (attempt + 1)
        print(f"Server busy, retrying in {wait}s...")
        time.sleep(wait)

if response is None:
    raise SystemExit("Gemini is still busy. Try again in a few minutes.")

tags = pd.DataFrame(json.loads(response.text)).set_index("id")
df = df.join(tags)
df.to_csv("reviews_tagged.csv", index=False)

print(df.groupby(["theme", "sentiment"]).size())