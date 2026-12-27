-- BigQuery · 공개용 예시 테이블명
SELECT
    a.id,
    a.contacts_count,
    a.user_id,
    CAST(invite_user_id AS INT64) AS invite_user_id
FROM `project.dataset.accounts_user_contacts` AS a
CROSS JOIN UNNEST(
    JSON_VALUE_ARRAY(a.invite_user_id_list)
) AS invite_user_id;
