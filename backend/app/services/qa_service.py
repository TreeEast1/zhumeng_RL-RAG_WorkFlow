from sqlmodel import Session, select

from app.db.models import QARecord, SchoolMajor, SchoolPolicy
from app.schemas.qa import ExtractedSlots, QAAskRequest, QAAskResponse
from app.services.retrieval_service import RetrievalService
from app.services.rule_service import RuleService
from app.utils.slot_extractor import extract_slots


class QAService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.rule_service = RuleService()
        self.retrieval_service = RetrievalService()

    def ask(self, payload: QAAskRequest) -> QAAskResponse:
        slots = extract_slots(payload.question)
        extracted = ExtractedSlots(**slots)

        clarification_question = self._build_clarification_question(payload.question, extracted)
        if clarification_question:
            response = QAAskResponse(
                answer="当前信息不足，建议先补充关键槽位后再回答。",
                clarification_needed=True,
                clarification_question=clarification_question,
                structured_hint="强基计划问答通常至少需要年份、省份、学校中的两个以上关键槽位。",
                warning="缺失关键槽位时直接回答，容易造成规则误判或事实幻觉。",
                extracted_slots=extracted,
                references=[],
            )
            self._save_record(payload.question, response, extracted)
            return response

        policy = self._find_policy(extracted)
        major = self._find_major(extracted)
        warning = None
        structured_hint = None

        if extracted.score_type:
            score_check = self.rule_service.validate_score(extracted.score_type, 680)
            warning = score_check.get("warning")  # TODO: use actual user score after score extraction is added.
            structured_hint = score_check.get("remark")

        if policy:
            mode_hint = self.rule_service.school_mode_hint(policy.school_mode, payload.question)
            if mode_hint:
                warning = mode_hint

        answer = self._build_answer(payload.question, extracted, policy, major)
        response = QAAskResponse(
            answer=answer,
            clarification_needed=False,
            clarification_question=None,
            structured_hint=structured_hint or "当前回答基于结构化示例数据与规则提示生成。",
            warning=warning,
            extracted_slots=extracted,
            references=self.retrieval_service.retrieve(payload.question),
        )
        self._save_record(payload.question, response, extracted)
        return response

    def _build_clarification_question(self, question: str, slots: ExtractedSlots) -> str | None:
        missing: list[str] = []
        if any(keyword in question for keyword in ["入围线", "录取", "招生", "专业"]):
            if not slots.year:
                missing.append("年份")
            if not slots.province:
                missing.append("省份")
            if not slots.school:
                missing.append("学校")
        elif not slots.school:
            missing.append("学校")

        if missing:
            return f"请先补充{ '、'.join(missing) }，再继续回答。"
        return None

    def _find_policy(self, slots: ExtractedSlots) -> SchoolPolicy | None:
        statement = select(SchoolPolicy)
        if slots.school:
            statement = statement.where(SchoolPolicy.school_name == slots.school)
        if slots.year:
            statement = statement.where(SchoolPolicy.year == slots.year)
        if slots.province:
            statement = statement.where(SchoolPolicy.province == slots.province)
        return self.session.exec(statement).first()

    def _find_major(self, slots: ExtractedSlots) -> SchoolMajor | None:
        statement = select(SchoolMajor)
        if slots.school:
            statement = statement.where(SchoolMajor.school_name == slots.school)
        if slots.year:
            statement = statement.where(SchoolMajor.year == slots.year)
        if slots.province:
            statement = statement.where(SchoolMajor.province == slots.province)
        if slots.major:
            statement = statement.where(SchoolMajor.major_name == slots.major)
        return self.session.exec(statement).first()

    def _build_answer(
        self,
        question: str,
        slots: ExtractedSlots,
        policy: SchoolPolicy | None,
        major: SchoolMajor | None,
    ) -> str:
        if major and "选科" in question:
            return (
                f"{major.school_name}{major.year}年{major.province}{major.major_name}的选科要求为"
                f"{major.subject_requirements}。"
            )

        if policy and "入围线" in question:
            return (
                f"{policy.school_name}{policy.year}年{policy.province}示例记录显示其模式为"
                f"{policy.school_mode}，入围方式为{policy.admission_mode}，入围分数类型为"
                f"{policy.entry_score_type}。"
            )

        return (
            "当前返回的是第一阶段 mock 回答。系统已抽取槽位并联动规则提示，"
            "后续会接入真实检索证据、规则链和事实校验。"
        )

    def _save_record(self, question: str, response: QAAskResponse, slots: ExtractedSlots) -> None:
        record = QARecord(
            question=question,
            answer=response.answer,
            province=slots.province,
            year=slots.year,
            school=slots.school,
            clarification_needed=response.clarification_needed,
            warning=response.warning,
        )
        self.session.add(record)
        self.session.commit()
