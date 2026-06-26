-- write your solution here
WITH inc_cte AS (
    SELECT
        MAX(CASE WHEN i.income = 'Basic' THEN i.percentage END) AS Basic,
        MAX(CASE WHEN i.income = 'Allowance' THEN i.percentage END) AS Allowance,
        MAX(CASE WHEN i.income = 'Others' THEN i.percentage END) AS Others
    FROM income i
),
dec_cte AS (
    SELECT
        MAX(CASE WHEN d.deduction = 'Insurance' THEN d.percentage END) AS Insurance,
        MAX(CASE WHEN d.deduction = 'Health' THEN d.percentage END) AS Health,
        MAX(CASE WHEN d.deduction = 'House' THEN d.percentage END) AS House
    FROM deduction d
)
SELECT
    s.emp_name AS EMPLOYEE,
    floor((s.base_salary * ec.Basic / 100)) Basic,
    floor((s.base_salary * ec.Allowance / 100)) Allowance,
    floor((s.base_salary * ec.Others / 100)) Others,
    floor((s.base_salary * (ec.Basic + ec.Allowance + ec.Others) / 100)) Gross,
    floor((s.base_salary * dc.Insurance / 100)) Insurance,
    floor((s.base_salary * dc.Health / 100)) Health,
    floor((s.base_salary * dc.House / 100)) House,
    floor((s.base_salary * (dc.Insurance + dc.Health + dc.House) / 100)) Total_Deduction,
    floor((s.base_salary * (ec.Basic + ec.Allowance + ec.Others - dc.Insurance - dc.Health - dc.House) / 100)) Net_Pay
FROM salary s, inc_cte ec, dec_cte d
ORDER BY s.emp_name ASCc;