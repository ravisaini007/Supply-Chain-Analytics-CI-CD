
-- 1. Monthly order volume

SELECT
    Order_Month,
    COUNT(*) AS Total_Orders

FROM supply_chain_orders

GROUP BY Order_Month
ORDER BY Order_Month;


-- 2. Monthly ordered and shipped quantities

SELECT
    Order_Month,

    SUM(Order_Quantity) AS Total_Ordered,

    SUM(Shipped_Quantity) AS Total_Shipped,

    ROUND(
        SUM(Shipped_Quantity) * 100.0 /
        NULLIF(SUM(Order_Quantity), 0), 2
    ) AS Fulfillment_Percentage

FROM supply_chain_orders

GROUP BY Order_Month
ORDER BY Order_Month;


-- 3. Monthly shipping cost

SELECT
    Order_Month,

    ROUND(
        SUM(Shipping_Cost), 2
    ) AS Total_Shipping_Cost

FROM supply_chain_orders

GROUP BY Order_Month
ORDER BY Order_Month;


-- 4. Monthly delivery performance

SELECT
    Order_Month,

    COUNT(*) AS Delivered_Orders,

    SUM(
        CASE
            WHEN On_Time_Delivery = 1 THEN 1
            ELSE 0
        END
    ) AS On_Time_Orders,

    ROUND(
        AVG(
            CASE
                WHEN On_Time_Delivery = 1 THEN 1.0
                ELSE 0.0
            END
        ) * 100, 2
    ) AS On_Time_Percentage

FROM supply_chain_orders

WHERE Order_Status = 'Delivered'

GROUP BY Order_Month
ORDER BY Order_Month;
