---
name: openclaw-collaboration
description: |
  OpenClaw-Hermes双智能体协同工作技能
  
  【角色定义】
  - OpenClaw：主控中枢 - 任务调度、资源管理、用户交互
  - Hermes：科研参谋 - 专业分析、数据处理、科研支持
  
  【协同任务路由】
  OpenClaw负责：日常监测、数据处理、图件生成、方法技能、值班报告、台站巡检
  Hermes负责：异常研判、深度分析、科研规律、方案优化
  
  【协同配置路径】
  - 主配置：/home/yr/.openclaw/workspace/collaboration_active.json
  - API配置：/home/yr/.openclaw/workspace/collaboration_config.json
  - 共享资源：/home/yr/.openclaw/workspace/shared/
  - 日志目录：/home/yr/.openclaw/workspace/logs/
  - 记忆库：/home/yr/.openclaw/workspace/memory/
  
  【核心原则】
  - 数据真实性优先：所有数据必须来自earthquake_assistant技能包
  - 工具透明性：必须记录使用的技能包和软件来源
  - 协同工作流：OpenClaw预处理 → Hermes深度分析 → OpenClaw整合报告

requires:
  bins:
    - python3
---
