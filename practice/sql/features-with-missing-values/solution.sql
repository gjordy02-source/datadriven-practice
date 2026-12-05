select
    *
from ml_features
where avg_val is null
order by feat_name
