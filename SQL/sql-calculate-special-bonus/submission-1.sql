-- Write your query below
select employee_id, 
case
    when name not like 'M%' and employee_id%2=1
    then 1*salary
    else 0*salary
end as bonus
from employees
order by employee_id;
