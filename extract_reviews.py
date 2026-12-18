import os, json
import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

raw = open("reviews_raw.txt", encoding="utf-8").read()

prompt = f"""Below is raw text copied from a product reviews section.
Extract each separate customer review as plain text.
Remove reviewer names, dates, star counts and 'helpful' counts.
Skip reviews that have no written text.
Return a JSON list of strings, maximum 40 reviews.

Raw text:
{raw[:30000]}
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config=types.GenerateContentConfig(response_mime_type="application/json"),
)

reviews = json.loads(response.text)
pd.DataFrame({"review": reviews}).to_csv("reviews.csv", index=False)
print(len(reviews), "reviews saved")