# PostgreSQL Best Practices

- Avoid SELECT * unless explicitly requested.
- Use WHERE clauses to reduce unnecessary data.
- Use JOINs instead of subqueries where appropriate.
- Prefer EXISTS over IN for large datasets when applicable.
- Use LIMIT when the user requests only a few results.
- Write readable SQL before attempting micro-optimizations.