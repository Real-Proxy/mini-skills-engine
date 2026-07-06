# Example

User Request

List all active employees.

Response

SELECT
    employee_id,
    employee_name,
    department
FROM employees
WHERE is_active = TRUE;

Explanation

Returns all active employees.