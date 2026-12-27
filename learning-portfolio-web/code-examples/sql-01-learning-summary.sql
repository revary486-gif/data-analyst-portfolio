-- 입력 테이블은 앞 단계에서 생성된 팀 마트 요약·이벤트 테이블
SELECT
    fp.user_id,
    COUNT(DISTINCT le.event_date) AS active_learning_days_postpay_30d,
    SUM(
        CASE
            WHEN le.event_name = 'complete_lesson'
             AND le.event_time < DATE_ADD(fp.first_payment_time, INTERVAL 31 DAY)
            THEN 1 ELSE 0
        END
    ) AS lesson_complete_postpay_30d
FROM tmp_first_payment_base AS fp
LEFT JOIN tmp_learning_events_after_payment AS le
    ON fp.user_id = le.user_id
GROUP BY fp.user_id, fp.first_payment_time;
