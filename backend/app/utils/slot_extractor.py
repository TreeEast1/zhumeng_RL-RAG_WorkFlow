import re


PROVINCES = ["北京", "上海", "浙江", "江苏", "山东", "广东", "河南", "四川", "湖北"]
SCHOOLS = ["北京大学", "清华大学", "复旦大学", "上海交通大学", "南京大学", "中国科学技术大学"]
MAJORS = ["数学与应用数学", "基础医学", "物理学", "化学", "生物科学"]
SCORE_TYPE_MAP = {
    "裸分": "gaokao_raw",
    "高考裸分": "gaokao_raw",
    "加权": "weighted_entry",
    "加权入围分": "weighted_entry",
    "综合成绩": "composite_score",
    "校测成绩": "school_test_score",
}


def extract_slots(question: str) -> dict[str, str | int | None]:
    year_match = re.search(r"(20\d{2})", question)
    province = next((item for item in PROVINCES if item in question), None)
    school = next((item for item in SCHOOLS if item in question), None)
    major = next((item for item in MAJORS if item in question), None)
    score_type = next((value for key, value in SCORE_TYPE_MAP.items() if key in question), None)

    return {
        "province": province,
        "year": int(year_match.group(1)) if year_match else None,
        "school": school,
        "major": major,
        "score_type": score_type,
    }
