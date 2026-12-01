with cte as (
    select 
        visited_on ,
        sum(amount) as amount
        from Customer 
        group by visited_on
),
cte2 as (
    select 
        visited_on,
        sum(amount) over(order by visited_on
        range between interval 6 day preceding and current row) as amount , 
        count(*) over(order by visited_on
        range between interval 6 day preceding and current row) as day_count
    from cte
)
select visited_on,
       amount , 
       round(amount / 7.0,2) as average_amount
       from cte2 
       where day_count = 7 
       order by visited_on;


-- Synced seamlessly with LeetHub Pro
-- Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
-- Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna