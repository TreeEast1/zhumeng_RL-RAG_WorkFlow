from pathlib import Path

import yaml

from app.core.config import get_settings


class RuleService:
    def __init__(self) -> None:
        settings = get_settings()
        rules_dir = settings.project_root / "backend" / "app" / "rules"
        self.score_rules = self._load_yaml(rules_dir / "score_rules.yaml")
        self.school_mode_rules = self._load_yaml(rules_dir / "school_mode_rules.yaml")
        self.clarification_rules = self._load_yaml(rules_dir / "question_clarification_rules.yaml")

    @staticmethod
    def _load_yaml(path: Path) -> dict:
        with path.open("r", encoding="utf-8") as file:
            return yaml.safe_load(file) or {}

    def validate_score(self, score_type: str, score: float) -> dict[str, str | bool | None]:
        if score_type == "gaokao_raw" and score > 750:
            return {
                "valid": False,
                "remark": "高考裸分通常不应超过 750。",
                "warning": "请确认该分数是否实际为加权入围分或综合成绩。",
            }

        if score_type == "weighted_entry":
            return {
                "valid": True,
                "remark": "该分数不是高考裸分。",
                "warning": "回答时应明确标注为加权入围分，避免与高考裸分混淆。",
            }

        return {
            "valid": True,
            "remark": "当前规则下分数合法。",
            "warning": None,
        }

    def school_mode_hint(self, school_mode: str | None, question: str) -> str | None:
        if "入围线" in question and school_mode == "pre_exam_special":
            return "该学校属于出分前校测/特殊模式，传统入围线概念可能不直接适用。"
        return None
