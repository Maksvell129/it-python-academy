

CREATE TABLE country (
    code VARCHAR(3) PRIMARY KEY,
    name VARCHAT(50)
);

AlTER TABLE orders RENAME TO orders_old;

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    total NUMERIC,
    FOREIGN KEY (user_id) REFERENCES users(id)
);


CREATE TABLE users2 (
    id INTEGER PRIMARY KEY,
    email TEXT UNIQUE
);


CREATE UNIQUE INDEX idx_users_email_unique
ON users(email);
