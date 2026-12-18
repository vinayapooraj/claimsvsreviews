import os, json, time
import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

claims = json.load(open("claims.json", encoding="utf-8"))
df = pd.read_csv("reviews_tagged.csv")
review_lines = "\n".join(
    f"- [{r.theme}/{r.sentiment}] {r.review}" for r in df.itertuples()
)

prompt = f"""You compare what a brand claims with what customers say.

Brand claims: {json.dumps(claims["benefit_claims"])}
Free-from claims: {json.dumps(claims["free_from_claims"])}

Customer reviews (theme/sentiment, then text):
{review_lines}

Pick the 6 claims that customers can actually judge from using the product
(for example hydration, lightweight feel, suits oily skin). Skip lab-style
claims like TEWL or radical scavenging.

Judge ONLY from the reviews above. If fewer than 3 reviews mention a claim,
the verdict must be "Not enough evidence".

Return JSON only, in this shape:
{{"rows": [{{"claim": "...", "what_reviews_say": "...",
"reviews_mentioning": 0, "verdict": "Holds up | Mixed | Contradicted | Not enough evidence"}}],
"insight": "3 short lines, plain English, honest about the small sample"}}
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

text = response.text.strip()
result, _ = json.JSONDecoder().raw_decode(text[text.index("{"):])
rows = pd.DataFrame(result["rows"])
counts = df.groupby(["theme", "sentiment"]).size().unstack(fill_value=0)

with pd.ExcelWriter("claims_vs_reviews.xlsx") as w:
    rows.to_excel(w, sheet_name="Claims vs Reviews", index=False)
    counts.to_excel(w, sheet_name="Theme counts")
    pd.DataFrame({"Insight": [result["insight"]]}).to_excel(
        w, sheet_name="Insight", index=False
    )

print(rows.to_string(index=False))
print("\nINSIGHT:", result["insight"])