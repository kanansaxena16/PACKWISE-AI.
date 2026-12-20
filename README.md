# PACKWISE AI

**AI-assisted packaging intelligence for material efficiency, storage geometry and product protection.**

PACKWISE AI is a hackathon MVP that evaluates packaging inputs and surfaces potential inefficiencies. It is designed as a decision-support prototype for retail, food and healthcare packaging contexts.

## Features
- Product and package dimension inputs
- Packaging-to-product weight ratio
- Approximate geometric void-space calculation
- Rule-based findings and packaging recommendations
- Category-specific validation reminders for food and healthcare
- Optional Gemini-generated narrative review
- CSV export

## Run locally

```bash
git clone https://github.com/YOUR-USERNAME/PACKWISE-AI.git
cd PACKWISE-AI
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Optional Gemini review
The core assessment works without an API key. Enter a Gemini API key in the sidebar to enable the optional AI narrative review. Never commit API keys or `.env` files.

## How calculations work
- Package volume = internal length × width × height.
- Product bounding-box volume = product length × width × height.
- Approximate void space = `max(0, 1 - product volume / package volume) × 100`.
- Packaging-to-product weight ratio = packaging weight / product weight × 100.
- The displayed efficiency score is a simple heuristic, not a certified sustainability rating.

These screening indicators do not account for product shape, cushioning geometry, stacking, compression, barrier properties, damage rates, carbon footprint, local recycling infrastructure or regulatory requirements.

## Safety and scope
PACKWISE AI does not certify packaging as safe, food-contact compliant, pharmaceutical compliant or transport-ready. Proposed alternatives require validation by qualified packaging professionals and product-specific tests. Food and medicine packaging must meet applicable laws, standards, barrier requirements, temperature conditions and traceability requirements.

## Project status
Hackathon prototype / proof of concept. Replace illustrative outputs with measured test results before making real-world impact claims.
