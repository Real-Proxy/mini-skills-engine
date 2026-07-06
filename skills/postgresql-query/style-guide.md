# PostgreSQL Style Guide

## Formatting

- Use uppercase SQL keywords.
- Use lowercase table and column names.
- Indent nested queries properly.
- Place each selected column on a new line.

## Naming

- Use meaningful aliases.
- Prefer explicit column names.
- Avoid ambiguous aliases.

Example

Good

SELECT
    employee_id,
    employee_name
FROM employees;

Avoid

SELECT * FROM employees;