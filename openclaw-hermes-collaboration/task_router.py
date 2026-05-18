#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
任务路由器 - 自动分配任务到 OpenClaw 或 Hermes v2.0
"""
import re
import json
import logging
from enum import Enum
from typing import Dict, List, Tuple, Optional
from datetime import datetime
from dataclasses import dataclass, asdict

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('TaskRouter')

class Executor(Enum):
    """执行者枚举"""
    OPENCLAW = "openclaw"
    HERMES = "hermes"

@dataclass
class RoutingDecision:
    """路由决策"""
    executor: str
    category: str
    complexity: str
    collaboration_required: bool
    reason: str
    workflow: List[str]
    timestamp: str
    
    def to_dict(self):
        return asdict(self)

class TaskRouter:
    """任务路由分发器"""
    
    def __init__(self, config_path: str = None):
        """
        初始化任务路由器
        
        Args:
            config_path: 配置文件路径
        """
        self.config_path = config_path or "/home/yr/.openclaw/workspace/collaboration_active.json"
        self.routing_log_file = "/home/yr/.openclaw/workspace/logs/task_routing.log"
        
        # 加载配置
        self.config = self._load_config()
        
        # 初始化路由规则
        self._init_routing_rules()
        
        logger.info("✅ 任务路由器初始化完成 (v2.0)")
    
    def _load_config(self) -> Dict:
        """加载配置文件"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            logger.warning(f"配置文件不存在：{self.config_path}, 使用默认配置")
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict:
        """获取默认配置"""
        return {
            "task_routing": {
                "openclaw_tasks": [
                    "日常监测", "数据处理", "GMT出图", "Python出图",
                    "地震学方法技能使用", "值班报告生成", "台站巡检",
                    "数据预处理", "绘图可视化", "结果整合", "统一回复"
                ],
                "hermes_tasks": [
                    "异常研判", "深度数据分析", "科研规律挖掘", "方案优化",
                    "异常机理分析", "结论研判", "科研思路总结"
                ],
                "trigger_keywords": {
                    "openclaw": ["监测", "数据处理", "绘图", "出图", "报告", "巡检", "预处理", "可视化"],
                    "hermes": ["异常", "分析", "研判", "科研", "规律", "优化", "机理"]
                }
            }
        }
    
    def _init_routing_rules(self):
        """初始化路由规则"""
        # OpenClaw 独立执行的任务模式
        self.openclaw_patterns = {
            '日常监测': [
                r'查询.*地震', r'近.*地震', r'监测报告', r'台站状态', 
                r'数据检查', r'统计报表', r'实时监测', r'震情速报', 
                r'常规统计', r'地震目录', r'震级.*统计'
            ],
            '数据处理': [
                r'转换.*格式', r'筛选.*数据', r'清洗数据', r'批量处理', 
                r'数据预处理', r'格式转换', r'seed.*sac', r'sac.*mat', 
                r'数据提取', r'数据整理', r'数据转换'
            ],
            'GMT出图': [
                r'gmt.*图', r'gmt.*绘制', r'gmt.*生成', r'gmt.*出图',
                r'mt.*图.*gmt', r'震源机制.*gmt', r'应力场.*gmt'
            ],
            'Python出图': [
                r'python.*图', r'python.*绘制', r'matplotlib', r'plt\.',
                r'seaborn', r'plotly', r'可视化.*python', r'出图.*python'
            ],
            '绘图可视化': [
                r'生成.*图', r'绘制.*图', r'出图', r'可视化', r'分布图',
                r'震中图', r'mt 图', r'b 值图', r'等震线', r'剖面图'
            ],
            '地震学方法技能使用': [
                r'地震查询', r'hypoDD', r'震相', r'速度模型', r'相位拾取',
                r'震相识别', r'重定位', r'earthquake_assistant', r'方法应用',
                r'定位计算', r'波形分析', r'应力场反演'
            ],
            '值班报告生成': [
                r'值班报告', r'日报', r'周报', r'月报', r'震情简报', 
                r'工作总结', r'运行报告', r'值班总结', r'定期报告', r'周报'
            ],
            '台站巡检': [
                r'巡检', r'设备状态', r'台站检查', r'设备巡检', r'网络连通', 
                r'电源检查', r'环境监测', r'台站状态'
            ],
            '数据预处理': [
                r'预处理', r'数据准备', r'数据质量', r'质量控制', r'数据清洗'
            ],
            '结果整合': [
                r'整合', r'汇总', r'整理结果', r'综合分析', r'结果汇总'
            ],
            '统一回复': [
                r'回复', r'总结', r'报告', r'反馈', r'最终报告'
            ]
        }
        
        # Hermes 协同分析的任务模式
        self.hermes_patterns = {
            '异常研判': [
                r'异常', r'震群', r'前兆', r'研判', r'异常分析', r'异常震群',
                r'前兆异常', r'空间异常', r'时序异常', r'异常识别', r'异常检测'
            ],
            '深度数据分析': [
                r'深度分析', r'详细研究', r'深入探究', r'综合分析', 
                r'机理分析', r'反演', r'断层几何', r'应力场', r'震源机制'
            ],
            '科研规律挖掘': [
                r'规律', r'科学研究', r'特征分析', r'探索性', r'聚类', 
                r'周期性', r'复发周期', r'活动性规律', r'时空分布', 
                r'统计特征', r'数据挖掘', r'模式识别'
            ],
            '方案优化': [
                r'优化', r'改进', r'最佳实践', r'方案设计', r'配置优化',
                r'网络优化', r'参数优化', r'流程优化', r'资源配置'
            ],
            '异常机理分析': [
                r'机理', r'机制分析', r'成因', r'原因分析', r'物理机制',
                r'动力过程', r'触发机制', r'演化过程'
            ],
            '结论研判': [
                r'结论', r'研判', r'评估', r'分析结论', r'科学解释',
                r'结果评估', r'结论推导'
            ],
            '科研思路总结': [
                r'科研', r'思路', r'总结', r'研究方向', r'科研建议',
                r'规律提炼', r'优化建议', r'研究总结'
            ]
        }
    
    def route_task(self, task_description: str, 
                   context: Dict = None) -> RoutingDecision:
        """
        路由任务到合适的执行者
        
        Args:
            task_description: 任务描述
            context: 上下文信息 (可选)
            
        Returns:
            RoutingDecision 对象
        """
        task_lower = task_description.lower()
        start_time = datetime.now()
        
        # Hermes 核心关键词（这些词表示需要深度分析）
        hermes_core_keywords = ['异常', '震群', '前兆', '研判', '机理', 
                               '深度分析', '科学研究', '规律', '优化', '科研']
        
        # 检查是否包含 Hermes 核心关键词
        has_hermes_keyword = any(kw in task_lower for kw in hermes_core_keywords)
        
        # 第一步：如果包含 Hermes 核心关键词，优先匹配 Hermes 任务
        if has_hermes_keyword:
            hermes_match = self._match_hermes_task(task_lower)
            if hermes_match and hermes_match[0] is not None:
                category, reason = hermes_match
                decision = RoutingDecision(
                    executor=Executor.HERMES.value,
                    category=category,
                    complexity="high",
                    collaboration_required=True,
                    reason=reason,
                    workflow=self._get_hermes_workflow(category),
                    timestamp=datetime.now().isoformat()
                )
                logger.info(f"🔵 Hermes 任务：{category} - {reason}")
                self._log_routing(task_description, decision)
                return decision
        
        # 第二步：匹配 OpenClaw 任务
        openclaw_match = self._match_openclaw_task(task_lower)
        if openclaw_match and openclaw_match[0] is not None:
            category, reason = openclaw_match
            # 特殊处理：如果匹配到"统一回复"但任务包含Hermes关键词，交给Hermes
            if category == "统一回复" and has_hermes_keyword:
                hermes_match = self._match_hermes_task(task_lower)
                if hermes_match and hermes_match[0] is not None:
                    category, reason = hermes_match
                    decision = RoutingDecision(
                        executor=Executor.HERMES.value,
                        category=category,
                        complexity="high",
                        collaboration_required=True,
                        reason=reason,
                        workflow=self._get_hermes_workflow(category),
                        timestamp=datetime.now().isoformat()
                    )
                    logger.info(f"🔵 Hermes 任务（统一回复但有科研关键词）：{category} - {reason}")
                    self._log_routing(task_description, decision)
                    return decision
            
            decision = RoutingDecision(
                executor=Executor.OPENCLAW.value,
                category=category,
                complexity="low",
                collaboration_required=False,
                reason=reason,
                workflow=self._get_openclaw_workflow(category),
                timestamp=datetime.now().isoformat()
            )
            logger.info(f"🟢 OpenClaw 任务：{category} - {reason}")
            self._log_routing(task_description, decision)
            return decision
        
        # 默认路由到 OpenClaw
        decision = RoutingDecision(
            executor=Executor.OPENCLAW.value,
            category="通用任务",
            complexity="unknown",
            collaboration_required=False,
            reason="未匹配特定模式，默认路由到 OpenClaw",
            workflow=self._get_openclaw_workflow("通用任务"),
            timestamp=datetime.now().isoformat()
        )
        logger.info(f"⚪ 默认任务：{task_description[:50]}...")
        
        # 记录路由日志
        self._log_routing(task_description, decision)
        
        return decision
    
    def _match_hermes_task(self, task_lower: str) -> Tuple[str, str]:
        """匹配 Hermes 任务"""
        for category, patterns in self.hermes_patterns.items():
            for pattern in patterns:
                if re.search(pattern, task_lower, re.IGNORECASE):
                    return category, f'匹配到 {category} 任务模式：{pattern}'
        return None, None
    
    def _match_openclaw_task(self, task_lower: str) -> Tuple[str, str]:
        """匹配 OpenClaw 任务"""
        for category, patterns in self.openclaw_patterns.items():
            for pattern in patterns:
                if re.search(pattern, task_lower, re.IGNORECASE):
                    return category, f'匹配到 {category} 任务模式：{pattern}'
        return None, None
    
    def _get_openclaw_workflow(self, category: str) -> List[str]:
        """获取 OpenClaw 工作流"""
        return [
            f"1. OpenClaw 接收 {category} 任务",
            "2. 解析任务参数",
            "3. 调用对应技能/工具",
            "4. 独立执行任务",
            "5. 返回结果给用户"
        ]
    
    def _get_hermes_workflow(self, category: str) -> List[str]:
        """获取 Hermes 工作流"""
        return [
            f"1. OpenClaw 接收 {category} 任务",
            "2. 识别为复杂任务，需要 Hermes 协同",
            "3. 发送任务到 Hermes",
            "4. Hermes 进行深度分析",
            "5. Hermes 返回分析结果",
            "6. OpenClaw 整合结果并统一回复"
        ]
    
    def _log_routing(self, task_description: str, decision: RoutingDecision):
        """记录路由日志"""
        import os
        
        log_entry = {
            "timestamp": decision.timestamp,
            "task": task_description,
            "executor": decision.executor,
            "category": decision.category,
            "complexity": decision.complexity,
            "collaboration": decision.collaboration_required,
            "reason": decision.reason
        }
        
        log_dir = os.path.dirname(self.routing_log_file)
        os.makedirs(log_dir, exist_ok=True)
        
        with open(self.routing_log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")
    
    def get_execution_plan(self, task_description: str) -> Dict:
        """
        获取完整执行计划
        
        Args:
            task_description: 任务描述
            
        Returns:
            执行计划字典
        """
        decision = self.route_task(task_description)
        
        return {
            "task": task_description,
            "decision": decision.to_dict(),
            "next_steps": decision.workflow,
            "estimated_time": self._estimate_time(decision.complexity),
            "required_resources": self._get_resources(decision.category)
        }
    
    def _estimate_time(self, complexity: str) -> str:
        """估算执行时间"""
        time_estimates = {
            "low": "< 5 分钟",
            "medium": "5-30 分钟",
            "high": "30 分钟 - 2 小时",
            "unknown": "未知"
        }
        return time_estimates.get(complexity, "未知")
    
    def _get_resources(self, category: str) -> List[str]:
        """获取所需资源"""
        resources_map = {
            "日常监测": ["earthquake_assistant", "数据库访问"],
            "数据处理": ["Python", "数据转换工具"],
            "GMT出图": ["GMT 6.0+", "地震学绘图库"],
            "Python出图": ["Python", "matplotlib", "plotly"],
            "绘图可视化": ["GMT", "matplotlib", "绘图工具"],
            "地震学方法技能使用": ["hypoDD", "相位拾取工具", "速度模型"],
            "值班报告生成": ["报告模板", "统计工具"],
            "台站巡检": ["设备监控", "网络测试"],
            "数据预处理": ["数据清洗工具", "质量控制工具"],
            "结果整合": ["报告生成器", "数据汇总工具"],
            "统一回复": ["报告模板", "结果整理"],
            "异常研判": ["统计分析", "模式识别", "Hermes 协同"],
            "深度数据分析": ["数值模拟", "反演算法", "Hermes 协同"],
            "科研规律挖掘": ["数据挖掘", "机器学习", "Hermes 协同"],
            "方案优化": ["优化工具", "仿真模拟", "Hermes 协同"],
            "异常机理分析": ["物理模型", "数值模拟", "Hermes 协同"],
            "结论研判": ["专家知识", "统计检验", "Hermes 协同"],
            "科研思路总结": ["文献检索", "知识图谱", "Hermes 协同"]
        }
        return resources_map.get(category, ["通用工具"])

def main():
    """测试任务路由器"""
    print("=" * 80)
    print("  任务路由器测试 v2.0")
    print("=" * 80)
    
    router = TaskRouter()
    
    # 测试用例
    test_cases = [
        # OpenClaw 独立执行
        ("查询河南近一周地震", "openclaw", "日常监测"),
        ("生成震中分布图", "openclaw", "绘图可视化"),
        ("使用 GMT 绘制震源机制图", "openclaw", "GMT出图"),
        ("使用 Python 绘制深度分布图", "openclaw", "Python出图"),
        ("转换 SEED 数据为 SAC 格式", "openclaw", "数据处理"),
        ("运行 hypoDD 重定位", "openclaw", "地震学方法技能使用"),
        ("生成值班日报", "openclaw", "值班报告生成"),
        ("巡检台站设备状态", "openclaw", "台站巡检"),
        ("数据预处理", "openclaw", "数据预处理"),
        
        # Hermes 协同分析
        ("异常震群分析", "hermes", "异常研判"),
        ("深度分析地震序列特征", "hermes", "深度数据分析"),
        ("挖掘地震活动性规律", "hermes", "科研规律挖掘"),
        ("优化监测网络方案", "hermes", "方案优化"),
        ("分析异常成因机理", "hermes", "异常机理分析"),
        ("结论研判与科学解释", "hermes", "结论研判"),
        ("科研思路总结", "hermes", "科研思路总结"),
        
        # 边界情况
        ("普通任务", "openclaw", "通用任务"),
    ]
    
    print(f"\n{'任务描述':<40} {'执行者':<12} {'类别':<15} {'复杂度':<10}")
    print("-" * 80)
    
    all_passed = True
    for task, expected_executor, expected_category in test_cases:
        plan = router.get_execution_plan(task)
        actual_executor = plan['decision']['executor'] or "unknown"
        actual_category = plan['decision']['category'] or "unknown"
        
        status = "✅" if (actual_executor == expected_executor) else "❌"
        
        if status == "❌":
            all_passed = False
        
        print(f"{status} {task:<40} {actual_executor:<12} {actual_category:<15} "
              f"{plan['decision']['complexity']:<10}")
    
    print("-" * 80)
    if all_passed:
        print("✅ 所有测试通过!")
    else:
        print("❌ 部分测试失败")
    
    # 显示详细执行计划示例
    print("\n" + "=" * 80)
    print("  执行计划示例")
    print("=" * 80)
    
    example_task = "异常震群深度分析"
    plan = router.get_execution_plan(example_task)
    
    print(f"\n任务：{example_task}")
    print(f"执行者：{plan['decision']['executor']}")
    print(f"类别：{plan['decision']['category']}")
    print(f"复杂度：{plan['decision']['complexity']}")
    print(f"需要协同：{plan['decision']['collaboration_required']}")
    print(f"原因：{plan['decision']['reason']}")
    print(f"预计时间：{plan['estimated_time']}")
    print(f"所需资源：{', '.join(plan['required_resources'])}")
    print("\n执行流程:")
    for step in plan['next_steps']:
        print(f"  {step}")
    
    print("\n" + "=" * 80)

if __name__ == "__main__":
    main()
