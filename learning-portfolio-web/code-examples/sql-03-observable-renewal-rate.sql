SELECT
    CASE
        WHEN is_pre_retention_comparable = 1 THEN 'pre'
        WHEN is_post_retention_comparable = 1 THEN 'post'
        ELSE 'other'
    END AS compare_group,
    COUNT(*) AS users,
    ROUND(
        SUM(CASE WHEN can_observe_60d = 1 THEN renewed_60d ELSE 0 END)
        / NULLIF(SUM(can_observe_60d), 0) * 100,
        2
    ) AS renewed_60d_rate_observable
FROM tmp_dm_user_subscription_retention_core
WHERE is_pre_retention_comparable = 1
   OR is_post_retention_comparable = 1
GROUP BY compare_group;
