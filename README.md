# ZhuMeng RL-RAG Workflow

面向中国“强基计划”垂直场景的 AI 工程仓库。这个项目不把目标定义为“做一个泛化聊天机器人”，而是构建一个可以持续积累数据资产、规则资产、检索资产、训练资产与评测资产的工作流平台。

仓库目标地址：<https://github.com/TreeEast1/zhumeng_RL-RAG_WorkFlow>

## 项目背景

强基计划是一个强规则、高语义密度、强时效性的垂直领域。通用大模型在这一场景里常见问题包括：

- 把“加权入围分”误当作“高考裸分”
- 混淆“综合成绩”“校测成绩”“最终录取标准”
- 不了解“复交南/出分前校测模式”和普通强基模式的差异
- 在“省份 / 年份 / 学校 / 专业 / 招生范围 / 转段率”等关键维度上发生幻觉
- 在缺失年份、省份、学校时直接编造答案，而不是先澄清

因此，本项目采用联合系统路线，而不是“只靠微调参数记忆事实”的路线。

## 项目理念

- 这个项目不是“只靠微调参数记忆事实”的方案
- 而是“结构化知识库 + 规则引擎 + RAG + 微调 + 评测”的联合系统
- 模型在垂直场景里的第一目标不是更会说，而是更少犯硬错误
- 这个仓库面向后续逐步积累强基计划领域的数据资产和训练资产

## 本项目解决什么问题

第一阶段优先解决底座搭建问题：

- 建立强基计划领域的数据目录、规则目录、训练配置目录和评测目录
- 提供可运行的 FastAPI 后端与 Next.js 前端原型
- 提供基础 SQLite 数据模型与示例数据
- 提供规则校验、槽位抽取、追问澄清的最小闭环
- 为后续 RAG、规则引擎、训练与评测扩展保留清晰接口

## 整体架构

```mermaid
flowchart TD
    A["原始数据<br/>PDF / Excel / 官方公告"] --> B["数据解析脚本<br/>scripts/"]
    B --> C["结构化数据资产<br/>data/processed/structured"]
    B --> D["文本分块资产<br/>data/processed/chunks"]
    C --> E["SQLite / 未来 PostgreSQL"]
    D --> F["Embedding & Vector Store<br/>Chroma 抽象层"]
    C --> G["规则配置<br/>YAML / JSON"]
    E --> H["Knowledge Service"]
    F --> I["Retrieval Service"]
    G --> J["Rule Service"]
    H --> K["QA Service"]
    I --> K
    J --> K
    K --> L["FastAPI API"]
    L --> M["Next.js Console"]
    C --> N["SFT / 偏好数据构建"]
    K --> N
    N --> O["训练工作流"]
    O --> P["评测体系"]
```

## 目录结构

```text
zhumeng_RL-RAG_WorkFlow/
  backend/               FastAPI 后端、规则、数据库模型、测试
  frontend/              Next.js + TypeScript + Tailwind 原型控制台
  data/                  原始数据、处理后数据、示例样本
  scripts/               数据导入、解析、知识库构建、评测脚本
  configs/               应用、检索、训练、评测配置
  docs/                  业务与架构设计文档
  docker/                前后端镜像定义
```

## 关键业务语义

项目中的核心语义对象会被严格区分：

- `gaokao_raw`：高考裸分
- `weighted_entry`：加权入围分
- `composite_score`：综合成绩
- `school_test_score`：校测成绩

项目同时显式建模学校模式：

- `standard_post_score`：普通高考出分后入围校测模式
- `pre_exam_special`：复交南等“出分前校测/特殊模式”

问答接口会优先提取并校验以下槽位：

- `province`
- `year`
- `school`
- `major`
- `score_type`

当关键槽位缺失时，系统默认优先澄清，而不是直接生成结论。

## 快速启动

### 1. 后端

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
make backend
```

默认服务地址：<http://127.0.0.1:8000>

可用接口：

- `GET /health`
- `GET /knowledge/list`
- `POST /qa/ask`
- `POST /rules/validate-score`
- `POST /datasets/import-structured`

### 2. 前端

```bash
cd frontend
npm install
npm run dev
```

默认地址：<http://127.0.0.1:3000>

### 3. 一键开发

```bash
make dev
```

### 4. 初始化示例数据

```bash
make seed
```

## 数据流 / 训练流 / 评测流

### 数据流

1. 原始 PDF / Excel / 官方说明进入 `data/raw/`
2. 解析脚本输出结构化表和文本块到 `data/processed/`
3. 结构化数据写入数据库，文本块进入检索层
4. 规则配置与结构化知识共同服务问答和校验

### 训练流

1. 从结构化知识、问答记录、人工规则中抽样
2. 构造 `SFT / 偏好数据`
3. 使用 `configs/training.yaml` 编排训练工作流
4. 输出模型版本、训练日志与评测结果

### 评测流

1. 使用标准化问题集与规则校验集
2. 评估槽位完整性、硬规则错误率、回答可追溯性
3. 将结果写入评测记录，用于后续迭代

## 目录说明

- `backend/app/services/`：服务层，尽量保持解耦，避免把业务逻辑堆在路由层
- `backend/app/rules/`：规则配置文件，采用 YAML 管理
- `data/examples/`：示例结构化资产和训练/评测样本
- `scripts/`：数据工程脚本入口
- `docs/`：面向业务扩展和工程迭代的设计文档

## Roadmap

### Phase 1

- 工程脚手架
- 基础 API
- 基础规则引擎
- SQLite 数据模型
- 前端控制台原型

### Phase 2

- Excel / PDF 解析增强
- Chroma 检索与知识块索引
- 问答引用来源返回
- 更细粒度规则冲突检测

### Phase 3

- SFT / 偏好数据自动构建
- 训练工作流编排
- 多维度评测看板
- 实际咨询系统接入

## 开发原则

- 先保证事实约束，再优化表达能力
- 先沉淀数据资产，再谈模型能力放大
- 先做清晰可扩展的模块边界，再逐步替换内部实现

## License

MIT
