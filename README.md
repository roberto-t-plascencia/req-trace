# req-trace

Turn requirement documents into traceable test cases with an LLM.

Validation teams write requirements in Word, PDF and XML, then write test cases by
hand and track which test covers which requirement. `req-trace` automates that loop:

```
spec (.docx / .pdf / .xml / .json)
   -> parse into Requirement records
   -> Claude drafts test cases as JSON
   -> validate the output (retry with feedback if it's wrong)
   -> traceability report: coverage, untested requirements, unknown references
   -> diff spec versions to flag tests that need review
```

The sample spec in `samples/` is for a fictional product (the WCP-100 wireless
charging pad) and is not based on any real product or standard.

## Status

Work in progress. The tests in `tests/` describe the intended behavior; the
modules are being implemented one at a time.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # add your ANTHROPIC_API_KEY
```

## Usage

```bash
python -m req_trace parse samples/charging_pad_spec.pdf
python -m req_trace report samples/charging_pad_spec.docx samples/tests.json
python -m req_trace diff samples/charging_pad_spec.json samples/charging_pad_spec_v2.json
python -m req_trace generate samples/charging_pad_spec.docx --out out/tests.json
uvicorn req_trace.api:app --reload  # webhook service on http://127.0.0.1:8000
pytest                              # run the tests
```

## Project layout

| Path | What it does |
| --- | --- |
| `req_trace/models.py` | `Requirement` and `TestCase` dataclasses |
| `req_trace/parsers/` | One parser per format, plus `parse_file()` to pick by extension |
| `req_trace/generate.py` | Prompting Claude and retrying with validation feedback |
| `req_trace/validate.py` | Schema checks on model output |
| `req_trace/trace.py` | Coverage report and spec diff |
| `req_trace/retry.py` | Exponential backoff for flaky calls |
| `req_trace/api.py` | FastAPI webhook with HMAC signature check and duplicate handling |
| `skills/generate-test-cases/` | A Claude skill for drafting test cases in the team's format |
| `tests/` | pytest suite; the LLM is mocked so tests never call a real model |

## Design choices

- **The LLM is a plain function** (`prompt -> text`), so it can be swapped or mocked.
- **Model output is never trusted:** every test case is validated, and failures go back
  to the model once as feedback before a human sees them.
- **Traceability works both ways:** untested requirements, and tests pointing at
  requirements that no longer exist.
