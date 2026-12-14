
-- 1. Total orders by product
SELECT
    Product_SKU,
    COUNT(*) AS Total_Orders
FROM supply_chain_orders
GROUP BY Product_SKU
ORDER BY Total_Orders DESC
LIMIT 10;


-- 2. Ordered and shipped quantities by product
SELECT
    Product_SKU,
    SUM(Order_Quantity) AS Total_Ordered,
    SUM(Shipped_Quantity) AS Total_Shipped,
    ROUND(
        SUM(Shipped_Quantity) * 100.0 /
        NULLIF(SUM(Order_Quantity), 0), 2
    ) AS Fulfillment_Percentage
FROM supply_chain_orders
GROUP BY Product_SKU
ORDER BY Total_Ordered DESC
LIMIT 10;


-- 3. Top 10 products by shipped quantity
SELECT
    Product_SKU,
    SUM(Shipped_Quantity) AS Total_Shipped
FROM supply_chain_orders
GROUP BY Product_SKU
ORDER BY Total_Shipped DESC
LIMIT 10;


-- 4. Shipping cost by product
SELECT
    Product_SKU,
    ROUND(SUM(Shipping_Cost), 2) AS Total_Shipping_Cost,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Shipping_Cost) / COUNT(*), 2)
        AS Average_Shipping_Cost_Per_Order
FROM supply_chain_orders
GROUP BY Product_SKU
ORDER BY Total_Shipping_Cost DESC
LIMIT 10;
