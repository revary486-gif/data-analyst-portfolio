# 입력: 초기 7일 군집 라벨이 있는 유저별 테이블
initial_profile_cols = [
    'vote_count_7d', 'received_ping_count_7d', 'active_days_7d',
    'voted_to_uniq_7d', 'received_from_uniq_7d', 'reciprocal_uniq_7d',
    'relation_union_7d', 'reciprocal_ratio_7d', 'relation_direction_7d'
]
initial_profile = cluster_base_B.groupby(
    ['cluster_B', 'cluster_type']
)[initial_profile_cols].agg(['mean', 'median'])

display(initial_profile.round(2))
