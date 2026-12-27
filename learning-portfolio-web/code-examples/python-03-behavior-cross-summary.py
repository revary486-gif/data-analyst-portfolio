import pandas as pd

# 전제: 입력 마트는 유저당 1행
exploration = post_user_activation_payment_dm[[
    "user_id", "paid_30d", "lesson_complete_prepay_7d", "unique_content_view_7d"
]].copy()

for source, target in [("lesson_complete_prepay_7d", "레슨_완료"), ("unique_content_view_7d", "콘텐츠_조회")]:
    exploration[target] = pd.cut(exploration[source], bins=[-1, 0, float("inf")], labels=["0회", "1회 이상"])

cross_summary = exploration.groupby(["레슨_완료", "콘텐츠_조회"], observed=False).agg(
    유저_수=("user_id", "nunique"),
    결제자_수=("paid_30d", "sum"),
    첫_결제율=("paid_30d", "mean"),
).reset_index()

cross_summary["첫_결제율"] = (cross_summary["첫_결제율"] * 100).round(2)

cross_summary
