# Example

User Request

Count employees in each department.

Response

SELECT
    department_id,
    COUNT(*) AS employee_count
FROM employees
GROUP BY department_id;