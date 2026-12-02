-- Write your query below
select distinct s.name
from sales_person s left join orders
on s.sales_id = orders.sales_id
where not exists (
    select * from company join orders
    on company.com_id = orders.com_id
    where name like 'CRIMSON'
    and orders.sales_id = s.sales_id
)