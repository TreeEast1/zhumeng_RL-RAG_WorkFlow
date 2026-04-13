# 数据 Schema 设计

## 设计原则

- 结构化字段优先，减少模糊文本依赖
- 保留来源字段，支持事实追溯
- 支持问答、训练、评测共用同一套数据资产

## 核心实体

### school_policy

- `school_name`: 学校名称
- `year`: 年份
- `province`: 省份
- `school_mode`: 学校模式，示例 `standard_post_score` / `pre_exam_special`
- `admission_mode`: 入围方式
- `before_score_exam`: 是否出分前校测
- `entry_score_type`: 入围分数类型
- `official_link`: 官方链接
- `source`: 数据来源

### school_major

- `school_name`: 学校名称
- `year`: 年份
- `province`: 省份
- `major_name`: 专业名称
- `subject_requirements`: 选科要求
- `enrollment_scope`: 招生范围说明
- `source`: 数据来源

### qa_record

- `question`: 用户问题
- `answer`: 系统回答
- `province`: 抽取省份
- `year`: 抽取年份
- `school`: 抽取学校
- `clarification_needed`: 是否需要继续澄清
- `warning`: 告警信息

### rule_config

- `rule_name`: 规则名
- `rule_type`: 规则类型
- `enabled`: 是否启用
- `content`: JSON/YAML 内容

## 分数语义规范

- `gaokao_raw`：高考裸分
- `weighted_entry`：加权入围分，必须显式标注非裸分
- `composite_score`：综合成绩
- `school_test_score`：校测成绩

## 槽位规范

问答层至少抽取：

- `province`
- `year`
- `school`
- `major`
- `score_type`

当问题涉及“入围线”“录取线”“专业计划”等事实时，`province` 和 `year` 默认视为关键槽位。
