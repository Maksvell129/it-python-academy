


SELECT name, email FROM users
WHERE id = 4;


CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    title VARCHAR(100),
    price REAL,
    category VARCHAT(50)
);


INSERT INTO products (id, title, price, category)
VALUES
    (4, 'Cola', 5.5, 'drinks'),
    (5, 'Fanta', 4.5, 'drinks'),
	(6, 'Kefir', 2.0, 'molochka');


SELECT * from products
ORDER BY price DESC


UPDATE users
SET name = 'John'
WHERE id = 3;




DELETE FROM products
WHERE title = 'Cheese';



CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    total REAL
);


INSERT INTO orders (id, user_id, total)
VALUES
    (1, 3, 50.5),
    (2, 2, 40.5),
	(3, 1, 20.0);


SELECT *
FROM users FULL JOIN orders ON users.id = orders.user_id;

SELECT COUNT(*) FROM users;
SELECT COUNT(*) FROM products WHERE category = 'molochka';
SELECT SUM(price) FROM products WHERE category = 'molochka';
SELECT AVG(price) FROM products;


SELECT
    user_id,
    COUNT(*) AS count
FROM orders
GROUP BY user_id
HAVING COUNT(*) > 1;




