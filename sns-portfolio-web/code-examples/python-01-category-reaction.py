import pandas as pd

# 입력: 질문·투표 레코드 테이블 question_df
reaction = question_df.copy()
for col in ["status_snapshot", "answer_status_snapshot"]:
    reaction[col] = reaction[col].astype("string").str.strip().str.upper()
read_values = pd.to_numeric(reaction["has_read_snapshot"], errors="coerce")

reaction = reaction.assign(
    is_initial_open=reaction["status_snapshot"].eq("I").fillna(False),
    is_answered=reaction["answer_status_snapshot"].isin(["A", "P"]),
    is_valid_answer=reaction["answer_status_snapshot"].isin(["N", "A", "P"]),
    is_read=read_values.eq(1).fillna(False),
    is_valid_read=read_values.isin([0, 1]),
)
category_summary = reaction.groupby(
    "question_category", as_index=False, observed=True, dropna=False
).agg(
    total_cnt=("question_record_id", "size"),
    initial_open_cnt=("is_initial_open", "sum"),
    answered_cnt=("is_answered", "sum"),
    valid_answer_cnt=("is_valid_answer", "sum"),
    read_cnt=("is_read", "sum"),
    valid_read_cnt=("is_valid_read", "sum"),
)

for metric, numerator, denominator in [
    ("초성 오픈율", "initial_open_cnt", "total_cnt"),
    ("답장 비율", "answered_cnt", "valid_answer_cnt"),
    ("투표 확인율", "read_cnt", "valid_read_cnt"),
]:
    category_summary[metric] = (
        category_summary[numerator].div(category_summary[denominator].where(
            category_summary[denominator].gt(0))) * 100
    ).round(2)

category_summary
