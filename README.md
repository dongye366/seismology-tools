# 地震学研究工具集

一个综合性的地震学研究代码仓库，包含统计地震学、波形互相关、地震层析成像和 AI 智能助手等工具。

## 目录结构

```
codes/
├── seismology/           # 地震学工具
│   ├── stats/            # 统计地震学
│   │   └── SeismoStats/  # 地震活动性统计分析
│   ├── correlation/      # 波形互相关
│   │   └── PyBCSEIS/     # BCSEIS 互相关计算
│   ├── tomography/       # 地震层析成像
│   │   └── TomoDD-SE/    # 双差层析成像
│   └── location/         # 地震定位
│       ├── rdseed/       # SEED 数据读取工具
│       └── ditingtool/   # 地震定位工具
├── ai-tools/             # AI 工具
│   ├── hermes/           # Hermes 智能助手
│   └── openclaw/         # OpenClaw 个人 AI 助手
├── gmt-scripts/          # GMT 绘图脚本
│   └── gmt_project/      # 地震绘图项目
├── workflows/            # 工作流
│   └── dtflow/           # 地震定位工作流
│       └── DTFlow/       # DTFlow 核心工具
├── utils/                # 工具脚本
│   └── scripts/          # 通用脚本
├── README.md             # 项目说明
├── USAGE_GUIDE.md        # 使用指南
└── .gitignore            # Git 忽略配置
```

## 模块说明

### 1. 统计地震学 (seismology/stats)

#### SeismoStats
- 地震活动性分析工具
- 功能：b值计算、完整性震级(Mc)估计、频率-震级分布绘图
- 来源：https://github.com/swiss-seismological-service/SeismoStats

### 2. 波形互相关 (seismology/correlation)

#### PyBCSEIS
- BCSEIS 地震波形互相关计算程序的 Python 实现
- 功能：生成双差定位所需的时差文件(dt.cc)
- 来源：https://github.com/Luojiahong/PyBCSEIS

### 3. 地震层析成像 (seismology/tomography)

#### TomoDD-SE
- 双差层析成像工具
- 功能：地震定位、速度结构反演、结果可视化

### 4. 地震定位 (seismology/location)

#### rdseed
- SEED 格式数据读取工具
- 功能：读取和处理 SEED 格式的地震数据

#### ditingtool
- 地震定位工具集
- 功能：地震定位、走时计算、结果分析

### 5. AI 工具 (ai-tools)

#### Hermes
- Hermes 个人 AI 助手
- 支持微信交互
- 集成地震学工具

#### OpenClaw
- OpenClaw 个人 AI 助手
- 支持多智能体协作

### 6. GMT 绘图脚本 (gmt-scripts)

#### gmt_project
- 地震学绘图项目
- 功能：地震分布图、震源机制解、应力场可视化

### 7. 工作流 (workflows)

#### DTFlow
- 地震定位工作流
- 包含相位拾取、定位、层析成像等模块

## 符号链接说明

所有子项目均通过符号链接引用原始位置，保持原始文件位置不变：

| 链接路径 | 原始位置 |
|----------|----------|
| seismology/stats/SeismoStats | /home/yr/work/SeismoStats |
| seismology/correlation/PyBCSEIS | /home/yr/work/PyBCSEIS |
| seismology/tomography/TomoDD-SE | /home/yr/work/TomoDD-SE |
| seismology/location/rdseed | /home/yr/rdseedv5.3.1 |
| seismology/location/ditingtool | /home/yr/dtmotion/ditingtool |
| ai-tools/hermes/workagent2 | /home/yr/workagent2 |
| ai-tools/openclaw/.openclaw | /home/yr/.openclaw |
| gmt-scripts/gmt_project | /home/yr/gmt_project |
| workflows/dtflow/DTFlow | /home/yr/worksoft/DTFlow |

## 安装与使用

### 环境要求
- Python 3.10+
- GMT 6.0.0+
- 依赖库：obspy, pandas, numpy, matplotlib 等

### 子项目安装

```bash
# SeismoStats
cd seismology/stats/SeismoStats
pip install -e .

# PyBCSEIS
cd seismology/correlation/PyBCSEIS
pip install -r requirements.txt

# TomoDD-SE
cd seismology/tomography/TomoDD-SE
pip install -e .
```

## 分支结构

| 分支 | 用途 |
|------|------|
| master | 主分支，稳定版本 |
| dev | 开发分支，最新功能 |
| feature/seismostats | SeismoStats 相关开发 |
| feature/pybcses | PyBCSEIS 相关开发 |
| feature/tomodd | TomoDD-SE 相关开发 |
| feature/ai-tools | AI 工具相关开发 |
| feature/gmt-scripts | GMT 脚本相关开发 |

## 贡献指南

1. Fork 仓库
2. 创建功能分支
3. 提交代码
4. 发起 Pull Request

## 许可证

各子项目保留各自的许可证：
- SeismoStats: AGPL-3.0
- PyBCSEIS: MIT
- TomoDD-SE: MIT

## 联系方式

如有问题，请提交 Issue 或联系开发者。