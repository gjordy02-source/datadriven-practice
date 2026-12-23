select
    department,
    fiscal_year,
    avg(metric_value) as avg_metric_value
from employee_metrics
group by department, fiscal_year
