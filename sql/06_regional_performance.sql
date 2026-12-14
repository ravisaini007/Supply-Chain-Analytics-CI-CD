
-- 1. Orders by region
SELECT
    Region,
    COUNT(*) AS Total_Orders
FROM supply_chain_orders
GROUP BY Region
ORDER BY Total_Orders DESC;


-- 2. Quantity fulfilment by region
SELECT
    Region,
    SUM(Order_Quantity) AS Total_Ordered,
    SUM(Shipped_Quantity) AS Total_Shipped,
    ROUND(
        SUM(Shipped_Quantity) * 100.0 /
        NULLIF(SUM(Order_Quantity), 0), 2
    ) AS Fulfillment_Percentage
FROM supply_chain_orders
GROUP BY Region
ORDER BY Fulfillment_Percentage DESC;


-- 3. Shipping cost by region
SELECT
    Region,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Shipping_Cost), 2) AS Total_Shipping_Cost,
    ROUND(SUM(Shipping_Cost) / COUNT(*), 2)
        AS Average_Cost_Per_Order
FROM supply_chain_orders
GROUP BY Region
ORDER BY Total_Shipping_Cost DESC;


-- 4. On-time delivery by region
SELECT
    Region,
    COUNT(*) AS Delivered_Orders,
    SUM(CASE WHEN On_Time_Delivery = 1 THEN 1 ELSE 0 END)
        AS On_Time_Orders,
    ROUND(
        AVG(CASE WHEN On_Time_Delivery = 1
            THEN 1.0 ELSE 0.0 END) * 100, 2
    ) AS On_Time_Percentage
FROM supply_chain_orders
WHERE Order_Status = 'Delivered'
GROUP BY Region
ORDER BY On_Time_Percentage DESC;
