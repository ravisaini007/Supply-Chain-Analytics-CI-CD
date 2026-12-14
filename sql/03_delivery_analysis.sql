
-- 1. Overall on-time delivery performance

SELECT
    COUNT(*) AS Total_Orders,

    SUM(
        CASE
            WHEN On_Time_Delivery = 1 THEN 1
            ELSE 0
        END
    ) AS On_Time_Orders,

    ROUND(
        SUM(
            CASE
                WHEN On_Time_Delivery = 1 THEN 1.0
                ELSE 0
            END
        ) * 100.0 / COUNT(*), 2
    ) AS On_Time_Delivery_Percentage

FROM supply_chain_orders
WHERE Order_Status = 'Delivered';


-- 2. Delayed orders

SELECT
    Order_ID,
    Warehouse,
    Expected_Delivery_Date,
    Delivery_Date,
    Delivery_Delay_Days

FROM supply_chain_orders

WHERE Order_Status = 'Delivered'
AND Delivery_Delay_Days > 0

ORDER BY Delivery_Delay_Days DESC
LIMIT 40;


-- 3. Average delivery delay by warehouse

SELECT
    Warehouse,

    ROUND(
        AVG(Delivery_Delay_Days), 2
    ) AS Average_Delay_Days

FROM supply_chain_orders

WHERE Order_Status = 'Delivered'
AND Delivery_Delay_Days > 0

GROUP BY Warehouse

ORDER BY Average_Delay_Days DESC;



-- 4. Delivery status distribution

SELECT
    CASE
        WHEN Delivery_Delay_Days <= 0 THEN 'On Time'
        WHEN Delivery_Delay_Days > 0 THEN 'Delayed'
        ELSE 'Unknown'
    END AS Delivery_Status,

    COUNT(*) AS Total_Orders

FROM supply_chain_orders

WHERE Order_Status = 'Delivered'

GROUP BY Delivery_Status;
