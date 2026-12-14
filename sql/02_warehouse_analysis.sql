
-- 1. Orders handled by each warehouse

SELECT
    Warehouse,
    COUNT(*) AS Total_Orders
FROM supply_chain_orders
GROUP BY Warehouse
ORDER BY Total_Orders DESC;


-- 2. Warehouse-wise quantity fulfilment

SELECT
    Warehouse,
    SUM(Order_Quantity) AS Total_Ordered,
    SUM(Shipped_Quantity) AS Total_Shipped,

    ROUND(
        SUM(Shipped_Quantity) * 100.0 /
        NULLIF(SUM(Order_Quantity), 0), 2
    ) AS Fulfillment_Percentage

FROM supply_chain_orders
GROUP BY Warehouse
ORDER BY Fulfillment_Percentage DESC;


-- 3. Warehouse-wise shipping cost

SELECT
    Warehouse,
    ROUND(SUM(Shipping_Cost), 2) AS Total_Shipping_Cost,
    COUNT(*) AS Total_Orders

FROM supply_chain_orders
GROUP BY Warehouse
ORDER BY Total_Shipping_Cost DESC;
