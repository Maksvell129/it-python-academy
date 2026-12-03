SELECT
    users.name,
    orders.id AS order_id,
    products.name AS product
FROM users
JOIN orders
    ON users.id = orders.user_id
JOIN order_items
    ON orders.id = order_items.order_id
JOIN products
    ON products.id = order_items.product_id;


SELECT *
FROM users
WHERE id IN (
    SELECT user_id
    FROM orders
    WHERE total >22
);


SELECT
    name,
    (
        SELECT COUNT(*)
        FROM orders
        WHERE orders.user_id = users.id
    ) AS orders_count
FROM users;



