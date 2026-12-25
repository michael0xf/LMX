-- Read the build catalogue. Emit one statement only for the exact signature.
WITH expected(idx, name, type) AS (
    VALUES (0, '', 'int'), (1, 'stmt', '@'),
           (2, 'id', '@char'), (3, 'sku', '@char'), (4, 'qty', 'int')
), target AS (
    SELECT number FROM method WHERE path = 'OrderStore\fields\bind'
), actual AS (
    SELECT idx, name, type FROM signature JOIN target ON method = number
)
SELECT 'INSERT INTO orders(' || group_concat(name, ',') ||
       ') VALUES(' || group_concat('?' || (idx - 1), ',') ||
       ') ON CONFLICT(id) DO NOTHING'
FROM (SELECT idx, name FROM actual WHERE idx >= 2 ORDER BY idx)
GROUP BY NULL
HAVING (SELECT count(*) FROM target) = 1
   AND (SELECT count(*) FROM actual) = (SELECT count(*) FROM expected)
   AND NOT EXISTS (SELECT * FROM expected EXCEPT SELECT * FROM actual);
