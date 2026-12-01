-- Write your query below
select student_id, exam_id, score
from exam_results e
where exam_id = (
    select min(exam_id) from exam_results
    where student_id=e.student_id and score = (
        select max(score) from exam_results
        where student_id=e.student_id
        group by student_id
    )
    group by student_id
)
order by student_id asc;