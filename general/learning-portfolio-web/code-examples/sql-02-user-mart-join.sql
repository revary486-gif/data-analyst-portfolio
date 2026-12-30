-- 전제: 각 요약 테이블은 user_id당 1행
SELECT
    fp.user_id,
    fp.first_payment_time,
    fp.first_plan_price,
    fp.can_observe_60d,
    COALESCE(pl.active_learning_days_postpay_30d, 0) AS active_learning_days_postpay_30d,
    COALESCE(rs.renewed_60d, 0) AS renewed_60d
FROM tmp_first_payment_base AS fp
LEFT JOIN tmp_postpay_learning_summary AS pl
    ON fp.user_id = pl.user_id
LEFT JOIN tmp_renew_summary AS rs
    ON fp.user_id = rs.user_id;
