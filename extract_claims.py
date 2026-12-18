import os, json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

with open("page_text.txt", encoding="utf-8") as f:
    page_text = f.read()

prompt = f"""You are analysing a skincare product page.
Extract ONLY what the brand claims about this one product.
Ignore discount codes, offers, shipping info and customer testimonials.

Return JSON with these keys:
- product_name
- price_inr
- skin_type (who it is for)
- benefit_claims (list of promises, e.g. hydrates, repairs)
- key_ingredients (list)
- free_from_claims (list, e.g. fragrance free)

Page text:
{page_text[:6000]}
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config=types.GenerateContentConfig(response_mime_type="application/json"),
)

claims = json.loads(response.text)
print(json.dumps(claims, indent=2))

with open("claims.json", "w", encoding="utf-8") as f:
    json.dump(claims, f, indent=2)