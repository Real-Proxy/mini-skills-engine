# Mini Skills Engine

This project is a simple implementation of the **Anthropic Skills** concept using the **Google Gemini API**.

The goal was to understand how Skills work and build a small prototype that demonstrates the overall idea. Instead of sending the same instructions to the LLM for every request, the application first selects the most relevant skill, loads its resources, and then generates the response.

## Features

- Discovers skills automatically from the `skills/` directory
- Uses Gemini to choose the most appropriate skill
- Dynamically loads the selected skill and its resources
- Builds the final prompt using the loaded resources
- Generates the final response using Gemini

## Skills Implemented

- Internal Email Communication
- Code Review
- PostgreSQL Query Generator

Each skill has its own `SKILL.md` file along with supporting documents like guidelines, templates, and examples.


## How it Works

```
User Query
      │
      ▼
Load Available Skills
      │
      ▼
LLM Selects the Best Skill
      │
      ▼
Load Skill Resources
      │
      ▼
Build Prompt
      │
      ▼
Generate Response
```

## Installation

Clone the repository

```bash
git clone <repository-url>
cd mini-skills-engine
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

```bash
source .venv/bin/activate
```

Install the dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GEMINI_API_KEY=YOUR_API_KEY
```

## Run

```bash
python app.py
```

## Example

**Input**

```
Generate a PostgreSQL query to list all employees hired after January 2024.
```

The application routes the request to the **postgresql-query** skill, loads the corresponding resources, builds the prompt, and returns the generated SQL query.
