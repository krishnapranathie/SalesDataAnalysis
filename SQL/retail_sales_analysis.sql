
USE retail_sales_db;

-- Create the Superstore table
CREATE TABLE IF NOT EXISTS superstore (
    `Row ID` INT,
    `Order ID` VARCHAR(50),
    `Order Date` DATETIME,
    `Ship Date` DATETIME,
    `Ship Mode` VARCHAR(50),
    `Customer ID` VARCHAR(30),
    `Customer Name` VARCHAR(100),
    `Segment` VARCHAR(50),
    `City` VARCHAR(100),
    `State` VARCHAR(100),
    `Country` VARCHAR(100),
    `Postal Code` VARCHAR(20),
    `Market` VARCHAR(50),
    `Region` VARCHAR(50),
    `Product ID` VARCHAR(50),
    `Category` VARCHAR(50),
    `Sub-Category` VARCHAR(50),
    `Product Name` TEXT,
    `Sales` DECIMAL(15,4),
    `Quantity` INT,
    `Discount` DECIMAL(6,4),
    `Profit` DECIMAL(15,4),
    `Shipping Cost` DECIMAL(15,4),
    `Order Priority` VARCHAR(30),
    `Year` INT,
    `Month` INT
);

-- Check table structure
DESCRIBE superstore;

-- Verify imported records
SELECT
    COUNT(*) AS total_rows,
    MIN(`Row ID`) AS first_row,
    MAX(`Row ID`) AS last_row
FROM superstore;


USE retail_sales_db;

-- 1. Overall Business Performance

SELECT
    COUNT(DISTINCT `Order ID`) AS total_orders,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    SUM(Quantity) AS total_quantity_sold,
    ROUND(AVG(Discount) * 100, 2) AS average_discount_percentage,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS profit_margin_percentage
FROM superstore;


-- 2. Sales and Profit by Category

SELECT
    Category,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(
        (SUM(Profit) / SUM(Sales)) * 100, 2
    ) AS profit_margin_percentage
FROM superstore
GROUP BY Category
ORDER BY total_sales DESC;


-- 3. Sales and Profit by Region

SELECT
    Region,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(
        (SUM(Profit) / SUM(Sales)) * 100, 2
    ) AS profit_margin_percentage
FROM superstore
GROUP BY Region
ORDER BY total_sales DESC;



-- 4. Sales and Profit by Customer Segment

SELECT
    Segment,
    COUNT(DISTINCT `Order ID`) AS total_orders,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(
        (SUM(Profit) / SUM(Sales)) * 100, 2
    ) AS profit_margin_percentage
FROM superstore
GROUP BY Segment
ORDER BY total_sales DESC;


-- 5. Monthly Sales and Profit Trends
SELECT
    `Month`,
    MONTHNAME(
        STR_TO_DATE(
            CONCAT('2020-', LPAD(`Month`, 2, '0'), '-01'),
            '%Y-%m-%d'
        )
    ) AS month_name,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit
FROM superstore
GROUP BY `Month`
ORDER BY `Month`;


-- 6. Yearly Sales and Profit Analysis

SELECT
    `Year`,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(
        (SUM(Profit) / SUM(Sales)) * 100, 2
    ) AS profit_margin_percentage
FROM superstore
GROUP BY `Year`
ORDER BY `Year`;


-- 7. Top 10 Most Profitable Products

SELECT
    `Product Name`,
    `Category`,
    `Sub-Category`,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit
FROM superstore
GROUP BY
    `Product Name`,
    `Category`,
    `Sub-Category`
ORDER BY total_profit DESC
LIMIT 10;


-- 8. Top 10 Least Profitable Products

SELECT
    `Product Name`,
    `Category`,
    `Sub-Category`,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit
FROM superstore
GROUP BY
    `Product Name`,
    `Category`,
    `Sub-Category`
ORDER BY total_profit ASC
LIMIT 10;


-- 9. Impact of Discounts on Profit

SELECT
    CASE
        WHEN Discount = 0 THEN '0% Discount'
        WHEN Discount <= 0.10 THEN '1-10% Discount'
        WHEN Discount <= 0.20 THEN '10-20% Discount'
        WHEN Discount <= 0.30 THEN '20-30% Discount'
        ELSE 'Above 30% Discount'
    END AS discount_category,

    COUNT(*) AS total_records,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(AVG(Discount) * 100, 2) AS average_discount_percentage

FROM superstore
GROUP BY discount_category
ORDER BY AVG(Discount);


-- 10. Sales and Profit by Sub-Category

SELECT
    `Sub-Category`,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(
        (SUM(Profit) / SUM(Sales)) * 100, 2
    ) AS profit_margin_percentage
FROM superstore
GROUP BY `Sub-Category`
ORDER BY total_profit ASC;

-- 11. Sales and Profit by Shipping Mode

SELECT
    `Ship Mode`,
    COUNT(DISTINCT `Order ID`) AS total_orders,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(AVG(`Shipping Cost`), 2) AS average_shipping_cost
FROM superstore
GROUP BY `Ship Mode`
ORDER BY total_sales DESC;

-- 12. Top 10 Customers by Sales

SELECT
    `Customer Name`,
    COUNT(DISTINCT `Order ID`) AS total_orders,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit
FROM superstore
GROUP BY `Customer Name`
ORDER BY total_sales DESC
LIMIT 10;

-- 13. Top 10 States by Sales

SELECT
    State,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit
FROM superstore
GROUP BY State
ORDER BY total_sales DESC
LIMIT 10;

-- 14. Sales and Profit by Market

SELECT
    Market,
    COUNT(DISTINCT `Order ID`) AS total_orders,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(
        (SUM(Profit) / SUM(Sales)) * 100, 2
    ) AS profit_margin_percentage
FROM superstore
GROUP BY Market
ORDER BY total_sales DESC;

-- 15. Year-over-Year Sales Growth

SELECT
    Year,
    ROUND(SUM(Sales), 2) AS total_sales,
    LAG(ROUND(SUM(Sales), 2)) OVER (
        ORDER BY Year
    ) AS previous_year_sales,
    ROUND(
        (
            SUM(Sales) -
            LAG(SUM(Sales)) OVER (ORDER BY Year)
        ) /
        LAG(SUM(Sales)) OVER (ORDER BY Year) * 100,
        2
    ) AS sales_growth_percentage
FROM superstore
GROUP BY Year
ORDER BY Year;

-- 16. Repeat Customer Analysis

SELECT
    COUNT(*) AS total_customers,
    SUM(CASE
        WHEN order_count > 1 THEN 1
        ELSE 0
    END) AS repeat_customers,
    SUM(CASE
        WHEN order_count = 1 THEN 1
        ELSE 0
    END) AS one_time_customers,
    ROUND(
        SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END)
        / COUNT(*) * 100,
        2
    ) AS repeat_customer_percentage
FROM (
    SELECT
        `Customer ID`,
        COUNT(DISTINCT `Order ID`) AS order_count
    FROM superstore
    GROUP BY `Customer ID`
) AS customer_orders;

-- 17. Sales and Profit by Order Priority

SELECT
    `Order Priority`,
    COUNT(DISTINCT `Order ID`) AS total_orders,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(AVG(`Shipping Cost`), 2) AS average_shipping_cost
FROM superstore
GROUP BY `Order Priority`
ORDER BY total_orders DESC;

-- 18. Quantity and Profit Analysis

SELECT
    Quantity,
    COUNT(*) AS total_records,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(AVG(Profit), 2) AS average_profit
FROM superstore
GROUP BY Quantity
ORDER BY Quantity;

-- 19. Average Order Value (AOV)

SELECT
    COUNT(DISTINCT `Order ID`) AS total_orders,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(
        SUM(Sales) / COUNT(DISTINCT `Order ID`),
        2
    ) AS average_order_value
FROM superstore;

-- 20. Yearly Profit Margin Analysis

SELECT
    Year,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(
        (SUM(Profit) / SUM(Sales)) * 100,
        2
    ) AS profit_margin_percentage
FROM superstore
GROUP BY Year
ORDER BY Year;