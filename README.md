# BriefReady

**Turn vague client requests into clear, actionable project briefs.**

BriefReady is a lightweight web application designed to help freelancers and small teams understand unclear project requirements before starting work.

Instead of making assumptions about what a client wants, BriefReady organizes the request into confirmed details, unclear requirements, and missing information.

## The Problem

Client requests are often incomplete or ambiguous. Important details such as scope, deadlines, deliverables, budget, and design expectations may be missing.

This can lead to misunderstandings, unnecessary revisions, and delays.

## Our Solution

BriefReady analyzes a client's project request and helps turn it into a structured project brief.

### Key Features

- **Requirement Classification:** Organizes information into Confirmed, Unclear, and Missing categories.
- **Vague Term Detection:** Highlights ambiguous words and phrases in the request.
- **Client Questions:** Suggests questions to clarify incomplete requirements.
- **Deliverables Checklist:** Creates a checklist of items to confirm before starting.
- **Editable Project Brief:** Generates a draft brief that users can review and modify.
- **Export Options:** Copy or download the generated brief as a text file.

## How It Works

1. Paste a client's project request into the application.
2. Click the analyze button.
3. Review the identified confirmed, unclear, and missing requirements.
4. Check the suggested questions and deliverables.
5. Edit and export the generated project brief.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Analysis | Python-based rule and pattern matching |
| Deployment | Render |

## Project Structure

```text
BriefReady/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── analyzer.py
│   └── static/
│       ├── index.html
│       ├── style.css
│       └── app.js
├── .gitignore
├── Dockerfile
├── render.yaml
└── requirements.txt
```

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/BriefReady.git
cd BriefReady
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate it**

Windows (Git Bash):

```bash
source venv/Scripts/activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Start the application**

```bash
uvicorn app.main:app --reload
```

**6. Open in your browser**

http://127.0.0.1:8000

## Deployment

The project includes a `render.yaml` configuration and a `Dockerfile` for deployment.

It can be deployed as a Python web service on [Render](https://render.com/).

## Current Implementation

The current MVP uses rule-based text analysis and pattern matching to identify potentially unclear or missing requirements. It does not currently use a trained machine learning model or an external AI API.

## Project Goal

To make project discussions clearer, reduce assumptions, and help freelancers and small teams establish a shared understanding with clients before beginning work.

---

**BriefReady — Clarity before commitment.**
