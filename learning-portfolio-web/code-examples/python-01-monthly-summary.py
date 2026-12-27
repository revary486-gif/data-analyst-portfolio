# 전제: final_retention은 유저당 1행인 분석 마트
monthly_users = final_retention.loc[
    final_retention["period_group"].eq("post_free_trial_removed") & final_retention["first_plan_price"].lt(100000)
].copy()

daily_summary = monthly_users.groupby("active_learning_days_postpay_30d").agg(
    유저_수=("user_id", "count"),
    갱신자_30일=("renewed_30d", "sum"),
    갱신자_60일=("renewed_60d", "sum"),
    갱신자_90일=("renewed_90d", "sum"),
).reset_index()

for period in (30, 60, 90):
    daily_summary[f"갱신율_{period}일"] = (daily_summary[f"갱신자_{period}일"] / daily_summary["유저_수"] * 100).round(1)

daily_summary
