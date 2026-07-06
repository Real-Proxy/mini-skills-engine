---
name: postgresql-query
description: Generates optimized PostgreSQL queries from natural language requests while following SQL best practices and formatting standards.
---

# When to use

Use this skill whenever the user asks to:

- Generate a PostgreSQL query
- Write SQL for PostgreSQL
- Explain a PostgreSQL query
- Optimize an existing PostgreSQL query
- Convert a requirement into PostgreSQL

# Resources

- style-guide.md
- best-practices.md
- output-format.md
- examples/basic-select.md
- examples/joins.md
- examples/aggregation.md

# Instructions

1. Understand the user's database request.
2. Load all supporting resources.
3. Generate a PostgreSQL query following the style guide.
4. Explain what the query does.
5. Mention any assumptions if the schema is incomplete.
7. If the database schema is not provided, make reasonable assumptions about table and column names. Clearly mention the assumptions after the query. Do not ask follow-up questions.