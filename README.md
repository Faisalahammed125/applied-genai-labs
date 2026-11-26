# Applied GenAI labs

Hands-on code for the 30-day study plan. The reading roadmap is separate: [applied-genai-roadmap](https://faisalahammed125.github.io/applied-genai-roadmap/).

## Day 1 — first model call

```bash
cd day-01-first-call
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GEMINI_API_KEY='your-key'
python first_call.py
```

Create the key at [Google AI Studio](https://aistudio.google.com/apikey). Keep it in the environment variable. Do not commit it.
