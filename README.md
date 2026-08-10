# Factory RFQ Engineering Coach

An evidence-first Codex Skill for learning, reviewing, and explaining trustworthy factory RFQ agents.

This portfolio project turns a real manufacturing inquiry scenario into a repeatable coaching system. It covers message and drawing extraction, candidate facts, provenance, conflict resolution, agent evaluation, release safety, production incidents, and honest portfolio storytelling.

## Why this exists

Factory RFQ automation is not just OCR plus a chatbot. A useful system must keep uncertain extraction separate from confirmed facts, preserve evidence, ask for clarification when sources conflict, protect deterministic pricing, and prove that a model change did not damage critical fields.

This Skill trains those decisions and requires observable evidence for each conclusion.

## Architecture

```mermaid
flowchart LR
    U["User request or project artifact"] --> R["SKILL.md router"]
    R --> L["Learn"]
    R --> V["Review"]
    R --> D["Drill"]
    R --> P["Portfolio"]
    L --> X["Load one domain reference"]
    V --> X
    D --> X
    P --> X
    X --> G["Produce one evidence gate"]
    G --> S["Deterministic local checkpoint"]
    S --> R
```

The top-level Skill stays small. Domain material is loaded only when a branch needs it. Learning state is updated by a standard-library Python script instead of free-form JSON rewriting.

## Repository layout

```text
skill/factory-rfq-engineering-coach/
  SKILL.md                  runtime router and completion criteria
  agents/openai.yaml        Codex UI metadata
  references/               RFQ domain knowledge loaded on demand
  scripts/state_tool.py     deterministic local learning state
evals/cases.json            behavioral evaluation cases
tests/test_state_tool.py    executable state-tool tests
```

## Example prompts

- “用这个 Skill 检查我的询单 Agent 架构，重点看候选事实和冲突处理。”
- “客户文字写 7075，图纸标题栏写 6061，你来面试我应该怎么处理。”
- “我要新增 T6、HRC 58-62、调质和退火识别，帮我定义验收和回滚。”
- “把我的 GitHub 项目整理成 FDE 作品集，但不要编造客户和业务指标。”

## Install in Codex

From the repository root in PowerShell:

```powershell
$skillSource = (Resolve-Path '.\skill\factory-rfq-engineering-coach').Path
$skillDestination = Join-Path $env:USERPROFILE '.codex\skills\factory-rfq-engineering-coach'
New-Item -ItemType Junction -Path $skillDestination -Target $skillSource
```

Then start a new Codex task and invoke `$factory-rfq-engineering-coach`.

## Local validation

```powershell
$env:PYTHONUTF8 = '1'
python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .\skill\factory-rfq-engineering-coach
python -m unittest discover -s .\tests -v
python -m json.tool .\evals\cases.json
```

## Authorship and provenance

The manufacturing domain boundaries, candidate-fact evidence model, AI-versus-deterministic boundary, conflict workflow, and release expectations originate from `99llt`'s factory RFQ project discussions. Codex assisted with scaffolding, wording, scripting, and tests.

The progressive-disclosure teaching pattern was inspired by [HA7CH/ha7ch-school](https://github.com/HA7CH/ha7ch-school). This repository is a clean-room implementation: it does not copy HA7CH course text, branding, exercises, scoring rules, or source material. The upstream repository did not declare a software license when this project was started on 2026-08-10.

## Status

Version `0.1`: installable Skill structure, six original domain references, deterministic learning state, and five behavioral eval cases. Real-user validation and measured coaching outcomes remain future work.

## License

MIT © 2026 99llt
