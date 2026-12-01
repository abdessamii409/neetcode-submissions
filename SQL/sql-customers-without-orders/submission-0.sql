-- Write your query below
select name from customers c
where not exists (
    select * from orders o
    where o.customer_id=c.id
)