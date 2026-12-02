import pandas as pd


def 정제(df):
	# 점수가 비어 있는 행을 제거합니다.
	score_text = df["점수"].astype("string").str.strip()
	df = df.loc[df["점수"].notna() & score_text.ne("")].copy()
	print(f"점수 결측 제거 후: {len(df)}행")

	# 모든 열이 완전히 같은 중복 행을 제거합니다.
	df = df.drop_duplicates()
	print(f"중복 제거 후: {len(df)}행")

	# 반과 과목의 앞뒤 공백을 제거합니다.
	df["반"] = df["반"].astype("string").str.strip()
	df["과목"] = df["과목"].astype("string").str.strip()
	print(f"공백 제거 후: {len(df)}행")

	# 점수가 0~100 범위의 정수인 행만 남깁니다.
	numeric_score = pd.to_numeric(df["점수"], errors="coerce")
	valid_score = numeric_score.between(0, 100) & numeric_score.mod(1).eq(0)
	df = df.loc[valid_score].copy()
	df["점수"] = numeric_score.loc[valid_score].astype("int64")
	print(f"점수 범위 정리 후: {len(df)}행")
	df = df.loc[df["과목"].eq("수학")].copy()
	print(f"수학 과목 필터링 후: {len(df)}행")

	return df


def 반별점수평균(df):
	return df.groupby("반")["점수"].mean()


def 과목별반별점수평균(df):
	return df.groupby(["과목", "반"])["점수"].mean()


def 반별점수통계(df):
	return (
		df.groupby("반")["점수"]
		.agg(개수="count", 평균="mean", 중앙값="median", 최댓값="max")
		.round(2)
	)
