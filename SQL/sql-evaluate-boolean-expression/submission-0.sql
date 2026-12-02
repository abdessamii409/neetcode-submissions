-- Write your query below
select left_operand, operator, right_operand, 
case
    when operator = '>'
    then (
        select case
        when (
            (select value from variables where name like left_operand)
            >
            (select value from variables where name like right_operand)
        )
        then true
        else false
        end
    )
    when operator = '<'
    then (
        select case
        when (
            (select value from variables where name like left_operand)
            <
            (select value from variables where name like right_operand)
        )
        then true
        else false
        end
    )
    else(
        select case
        when (
            (select value from variables where name like left_operand)
            =
            (select value from variables where name like right_operand)
        )
        then true
        else false
        end
    )
end as value
from expressions
