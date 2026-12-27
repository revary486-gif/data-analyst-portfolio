-- MySQL · 질문별 기록 집계 부분 발췌
SELECT
    question_id,
    COUNT(*) AS cnt,
    ROUND(
        COUNT(*) / SUM(COUNT(*)) OVER(),
        4
    ) * 100 AS ratio
FROM final.accounts_userquestionrecord
GROUP BY question_id
ORDER BY ratio DESC;
