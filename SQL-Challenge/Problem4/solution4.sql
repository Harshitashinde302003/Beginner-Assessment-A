-- write your solution here
SELECT
    di.product_id,
    di.day_indicator,
    di.dates
FROM day_indicator di 
WHERE SUBSTRING(
    day_indicator,
        CASE
            WHEN EXTRACT(DOW FROM di.dates) = 0 THEN 7
            ELSE EXTRACT(DOW FROM di.dates)::INT
        END,
        1
    ) = '1'
ORDER BY di.product_id, di.dates;