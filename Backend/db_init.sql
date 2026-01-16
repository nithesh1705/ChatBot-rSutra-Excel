CREATE DATABASE IF NOT EXISTS sales_db;
USE sales_db;

CREATE TABLE IF NOT EXISTS sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE,
    region VARCHAR(50),
    product VARCHAR(50),
    revenue FLOAT
);

-- Seed data
INSERT INTO sales (date, region, product, revenue) VALUES
('2023-01-01', 'North', 'Widget A', 1000.50),
('2023-01-02', 'South', 'Widget B', 1500.00),
('2023-01-03', 'East', 'Widget A', 1200.00),
('2023-01-04', 'West', 'Widget C', 800.25),
('2023-01-05', 'North', 'Widget B', 1100.00),
('2023-01-06', 'South', 'Widget A', 950.00),
('2023-01-07', 'East', 'Widget C', 1300.75),
('2023-01-08', 'West', 'Widget B', 1400.00),
('2023-01-09', 'North', 'Widget C', 900.50),
('2023-01-10', 'South', 'Widget A', 1600.00);
