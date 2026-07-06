# Example

User Request

Show employees and their department names.

Response

SELECT
    e.employee_name,
    d.department_name
FROM employees e
JOIN departments d
ON e.department_id = d.department_id;