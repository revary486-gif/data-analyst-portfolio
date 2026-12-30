-- BigQuery · 공개용 예시 테이블명
-- 기존 분석의 대상 선정 흐름을 확인하는 재집계 쿼리
WITH all_users AS (
    SELECT DISTINCT id AS user_id FROM `project.preprocessed.user` WHERE id IS NOT NULL
), voters AS (
    SELECT DISTINCT user_id FROM `project.preprocessed.question_record` WHERE user_id IS NOT NULL
), cohort AS (
    SELECT DISTINCT id AS user_id FROM `project.ten_preprocessed.user` WHERE id IS NOT NULL
), cohort_flags AS (
    SELECT c.user_id, v.user_id IS NOT NULL AS has_vote_record
    FROM cohort c LEFT JOIN voters v USING (user_id)
)
SELECT
    (SELECT COUNT(*) FROM all_users) AS total_users, (SELECT COUNT(*) FROM voters) AS recorded_voters,
    (SELECT COUNT(*) FROM all_users JOIN voters USING (user_id)) AS matched_voters,
    COUNT(*) AS selected_school_users, COUNTIF(has_vote_record) AS users_with_vote_record,
    COUNTIF(NOT has_vote_record) AS users_without_vote_record,
    ROUND(SAFE_DIVIDE(
        (SELECT COUNT(*) FROM all_users JOIN voters USING (user_id)), (SELECT COUNT(*) FROM all_users)
    ) * 100, 2) AS record_coverage_pct
FROM cohort_flags;
