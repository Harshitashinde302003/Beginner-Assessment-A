-- write your solution here
with group_cte as (
select
	js.row_id,
	js.job_role,
	js.skills,
	count(js.job_role )
	over(order by js.row_id) as cnt
from job_skills js
)
select
	gc.row_id,
	max(gc.job_role ) over(partition by gc.cnt ) as job_role,
	gc.skills 
from group_cte gc;