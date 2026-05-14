# 代码仓库使用指南

## 概述

本仓库包含地震学研究相关的代码工具集，通过符号链接方式组织，保持原始文件位置不变。

## 目录结构说明

### 顶层目录

```
codes/
├── seismology/      # 地震学工具模块
├── ai-tools/        # AI 智能助手
├── workflows/       # 工作流工具
├── utils/           # 通用工具脚本
├── README.md        # 项目说明
├── USAGE_GUIDE.md   # 使用指南（本文件）
└── .gitignore       # Git 忽略配置
```

### seismology/ - 地震学工具

| 子目录 | 内容 | 说明 |
|--------|------|------|
| stats/ | SeismoStats | 统计地震学分析工具 |
| correlation/ | PyBCSEIS | 波形互相关计算 |
| tomography/ | TomoDD-SE | 双差层析成像 |
| location/ | (预留) | 地震定位工具 |

### ai-tools/ - AI 工具

| 子目录 | 内容 | 说明 |
|--------|------|------|
| hermes/ | Hermes Agent | 个人 AI 助手，支持微信交互 |
| openclaw/ | OpenClaw | 个人 AI 助手，多智能体协作 |

### workflows/ - 工作流

| 子目录 | 内容 | 说明 |
|--------|------|------|
| dtflow/ | DTFlow | 地震定位工作流 |

## 符号链接说明

所有子项目均通过符号链接引用原始位置：

```
seismology/stats/SeismoStats -> /home/yr/work/SeismoStats
seismology/correlation/PyBCSEIS -> /home/yr/work/PyBCSEIS
seismology/tomography/TomoDD-SE -> /home/yr/work/TomoDD-SE
ai-tools/hermes -> /home/yr/workagent2
ai-tools/openclaw -> /home/yr/.openclaw
workflows/dtflow -> /home/yr/worksoft/DTFlow
```

## 快速开始

### 1. 克隆仓库

```bash
git clone <repository-url>
cd codes
```

### 2. 安装子项目

#### SeismoStats

```bash
cd seismology/stats/SeismoStats
source venv/bin/activate
pip install -e .
```

#### PyBCSEIS

```bash
cd seismology/correlation/PyBCSEIS
source venv/bin/activate
pip install obspy pandas pyasdf pygmt
```

#### TomoDD-SE

```bash
cd seismology/tomography/TomoDD-SE
pip install -e .
```

### 3. 使用 AI 工具

#### Hermes Agent

```bash
cd ai-tools/hermes/Hermes
./start_hermes.sh
```

#### OpenClaw

```bash
cd ai-tools/openclaw
npx @openclaw/claw start
```

## Git 分支管理

### 分支结构

| 分支 | 用途 | 更新频率 |
|------|------|----------|
| master | 主分支，稳定版本 | 低 |
| dev | 开发分支，最新功能 | 高 |
| feature/seismostats | SeismoStats 开发 | 按需 |
| feature/pybcses | PyBCSEIS 开发 | 按需 |
| feature/tomodd | TomoDD-SE 开发 | 按需 |
| feature/ai-tools | AI 工具开发 | 按需 |

### 工作流程

1. **从 dev 分支创建功能分支**
```bash
git checkout dev
git checkout -b feature/new-feature
```

2. **开发完成后合并到 dev**
```bash
git checkout dev
git merge feature/new-feature
```

3. **发布版本时合并到 master**
```bash
git checkout master
git merge dev
git tag v1.0.0
```

## 提交规范

### 提交信息格式

```
<type>: <description>

<optional body>
```

### 类型说明

| 类型 | 说明 |
|------|------|
| feat | 新增功能 |
| fix | 修复 bug |
| docs | 更新文档 |
| refactor | 代码重构 |
| test | 添加测试 |
| chore | 其他维护工作 |

### 示例

```
feat: 添加 SeismoStats b值计算功能

- 实现 estimate_b 函数
- 添加完整震级 Mc 参数支持
- 编写单元测试
```

## 环境配置

### 环境变量

```bash
# SeismoStats
export SEISMOSTATS_HOME=/home/yr/work/SeismoStats

# PyBCSEIS
export PYBCSEIS_HOME=/home/yr/work/PyBCSEIS
export BCSEIS_BIN=$PYBCSEIS_HOME/BCSEIS/linuxbin

# TomoDD-SE
export TOMODD_HOME=/home/yr/work/TomoDD-SE

# 添加到 PATH
export PATH=$BCSEIS_BIN:$PATH
```

### Python 虚拟环境

每个子项目都有独立的虚拟环境：

- SeismoStats: `seismology/stats/SeismoStats/venv`
- PyBCSEIS: `seismology/correlation/PyBCSEIS/venv`
- Hermes: `ai-tools/hermes/Hermes/venv`

## 注意事项

1. **符号链接**：所有子项目均为符号链接，修改文件会影响原始位置
2. **虚拟环境**：每个项目有独立环境，避免版本冲突
3. **数据文件**：大型数据文件（如 HDF5、SAC）不在版本控制中
4. **配置文件**：敏感配置（API key 等）不在版本控制中

## 常见问题

### Q: 符号链接失效怎么办？

A: 重新创建符号链接：
```bash
ln -s /home/yr/work/SeismoStats seismology/stats/SeismoStats
```

### Q: 如何更新子项目？

A: 进入子项目目录执行 git pull：
```bash
cd seismology/stats/SeismoStats
git pull origin main
```

### Q: 如何添加新工具？

A: 在对应分类目录下创建符号链接：
```bash
ln -s /path/to/new-tool seismology/new-tool
```

## 联系方式

如有问题，请提交 Issue 或联系仓库管理员。