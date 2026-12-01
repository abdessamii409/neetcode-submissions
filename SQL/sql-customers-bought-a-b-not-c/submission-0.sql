-- Write your query below
select distinct c.customer_id, c.customer_name 
from customers c join orders o
on c.customer_id=o.customer_id
where 
exists (select * from orders o1 where product_name like 'A' and o1.customer_id=c.customer_id)
and 
exists (select * from orders o2 where product_name like 'B' and o2.customer_id=c.customer_id)
and
not exists (select * from orders o3 where product_name like 'C' and o3.customer_id=c.customer_id)
order by c.customer_name