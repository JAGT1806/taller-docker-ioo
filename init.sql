
CREATE TABLE IF NOT EXISTS products (
    id       SERIAL PRIMARY KEY,
    name   VARCHAR(100) NOT NULL,
    price   NUMERIC(10,2) NOT NULL,
    amount INTEGER NOT NULL DEFAULT 0
);

INSERT INTO productos (name, price, amount) VALUES
  ('Cuaderno universitario', 4500.00, 50),
  ('Esfero azul', 1200.00, 200);