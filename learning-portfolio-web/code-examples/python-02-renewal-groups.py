# 먼저 01번의 월간 유저·일수별 집계 코드를 실행
def activity_group(days):
    if 0 <= days <= 3:
        return "0~3일"
    elif 4 <= days <= 32:
        return "4일 이상"
    return "확인 필요"

group_input = daily_summary.copy()
group_input["활동_구간"] = group_input["active_learning_days_postpay_30d"].apply(lambda x: activity_group(x))

group_summary = group_input.groupby("활동_구간").agg(
    유저_수=("유저_수", "sum"),
    갱신자_60일=("갱신자_60일", "sum"),
).reindex(["0~3일", "4일 이상"]).reset_index()

group_summary["갱신율_60일"] = (group_summary["갱신자_60일"] / group_summary["유저_수"] * 100).round(1)

group_summary
