
-- 1. Total number of orders
SELECT
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM supply_chain_orders;


-- 2. Total ordered quantity
SELECT
    SUM(Order_Quantity) AS Total_Ordered_Quantity
FROM supply_chain_orders;


-- 3. Total shipped quantity
SELECT
    SUM(Shipped_Quantity) AS Total_Shipped_Quantity
FROM supply_chain_orders;


-- 4. Total shipping cost
SELECT
    ROUND(SUM(Shipping_Cost), 2) AS Total_Shipping_Cost
FROM supply_chain_orders;


-- 5. Order status distribution
SELECT
    Order_Status,
    COUNT(*) AS Total_Orders
FROM supply_chain_orders
GROUP BY Order_Status
ORDER BY Total_Orders DESC;
