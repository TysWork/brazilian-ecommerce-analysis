CREATE DATABASE IF NOT EXISTS olist_ecommerce;

CREATE USER IF NOT EXISTS 'olist_user'@'localhost'
IDENTIFIED BY 'password';

GRANT ALL PRIVILEGES ON olist_ecommerce.*
TO 'olist_user'@'localhost';

CREATE INDEX idx_reviews_order_id
ON order_reviews(order_id);

FLUSH PRIVILEGES;
