# Placement Prep AI

`placement_prep_ai` is a Streamlit + Gemini practice platform for B.Tech students preparing for GATE General Aptitude and campus placement tests such as TCS NQT, Deloitte, Accenture, Infosys, IBM, and Amazon.

## What it does

- Generates one original MCQ at a time with Gemini using structured JSON output.
- Uses decoupled prompt files for system behavior and dynamic question requests.
- Adapts difficulty upward after strong accuracy and downward after weak accuracy.
- Stores attempts in MongoDB when configured and mirrors solved attempts into a local CSV fallback.
- Shows a dashboard for topic-level accuracy and solving-time trends.

## Project structure

- `app.py`: Streamlit launch page.
- `pages/`: Streamlit pages for home, aptitude, reasoning, verbal, coding, and dashboard.
- `ai/`: configuration, Gemini generation service, and question models.
- `database/`: MongoDB repository layer.
- `prompts/`: system prompts and generation prompt templates.
- `schemas/`: Gemini response schema and persisted question schema.
- `utils/`: Streamlit support, analytics helpers, timer, and CSV logging.

## Environment variables

Create a `.env` file with:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.6-flash
MONGODB_URI=your_mongodb_connection_string
DATABASE_NAME=placement_prep_ai
QUESTION_COLLECTION=questions
SESSION_COLLECTION=sessions
USER_COLLECTION=users
APP_NAME=Placement Prep AI
TIMEZONE=Asia/Kolkata
DEBUG=false
```

MongoDB is optional for local development. If it is not configured, the app still works with CSV attempt logging.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Test locally

```bash
python -m unittest discover -s tests -v
```
