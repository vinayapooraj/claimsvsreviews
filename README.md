# Claims vs Reviews Analyzer

A small AI tool that checks whether a skincare product lives up to its marketing. It reads what the brand **claims** on its product page, reads what customers **say** in reviews, and gives each claim a verdict.

## How it works

1. `scrape_page.py` pulls the text from a product page.
2. `extract_claims.py` uses Gemini to list the brand's claims (benefits, ingredients, free-from claims) into `claims.json`.
3. `extract_reviews.py` uses Gemini to pull individual customer reviews out of raw copied text.
4. `tag_reviews.py` tags each review by theme (hydration, texture, results, etc.) and sentiment.
5. `compare.py` compares claims against reviews, gives each claim a verdict (Holds up / Mixed / Contradicted / Not enough evidence), and saves everything to `claims_vs_reviews.xlsx`.

## Tech

Python, Pandas, Requests, BeautifulSoup, Google Gemini API, Excel (openpyxl)

## Sample result

Tested on one moisturizer with 25 customer reviews. The lightweight and oil-free claims held up. Claims about hydration, soothing and clear skin came out mixed. See `claims_vs_reviews.xlsx`.

## Limitations

- Small sample: one product, 25 reviews, so results are indicative only.
- Reviews were copied manually, and Gemini's output was spot-checked against the raw reviews.
- AI-generated verdicts and summaries can contain mistakes, so they should be checked before use.

## Run it yourself

1. Install packages: `pip install python-dotenv google-genai pandas requests beautifulsoup4 openpyxl`
2. Create a `.env` file with `GEMINI_API_KEY=your_key`
3. Run the scripts in the order above.

## Next steps

Add more products and competitors, and scrape reviews automatically.
