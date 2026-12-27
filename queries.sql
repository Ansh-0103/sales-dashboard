-- Q1: total revenue
select sum(coalesce(amount,quantity*unit_price)) as revenue from sales;
-- Q2: revenue per product, biggest first
select sum(coalesce(amount,quantity*unit_price)) as revenue_per_product from sales group by product order by revenue_per_product desc;
 -- Q3: revenue per city, biggest first
select city,sum(coalesce(amount,quantity*unit_price)) as revenue_per_city from sales group by city order by revenue_per_city desc;
 -- Q4: revenue per month, in month order
SELECT MONTH(date) AS month,SUM(COALESCE(amount, quantity * unit_price)) AS revenue
FROM sales
GROUP BY MONTH(date)
ORDER BY MONTH(date);
-- Q5: average order value
select round(avg(coalesce(amount,quantity*unit_price)),2) as average_order_value from sales;
-- Q6: units sold per product, biggest first
select product,sum(quantity) as unit_sold_per_product from sales group by product order by unit_sold_per_product desc;