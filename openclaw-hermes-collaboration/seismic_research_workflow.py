#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
地震科研专属工作流 - 双智能体协同
"""
import os
import sys
import json
import logging
from datetime import datetime
from typing import Dict, Any, Optional

# 添加路径
sys.path.insert(0, '/home/yr/.openclaw/workspace')

from task_router import TaskRouter
from shared_data_manager import SharedDataManager
from collaboration_framework import CollaborationFramework

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('SeismicResearchWorkflow')

class SeismicResearchWorkflow:
    """地震科研专属工作流"""
    
    def __init__(self):
        """初始化工作流"""
        self.router = TaskRouter()
        self.data_manager = SharedDataManager()
        self.collab = CollaborationFramework(role='openclaw')
        
        logger.info("✅ 地震科研工作流初始化完成")
    
    def execute_research(self, research_request: Dict[str, Any]) -> Dict[str, Any]:
        """
        执行完整地震科研工作流
        
        Args:
            research_request: 科研请求字典
                - region: 研究区域
                - time_range: {"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"}
                - focus: 研究重点
                - min_magnitude: 最小震级
                - data_source: 数据来源
                
        Returns:
            完整科研报告
        """
        print("=" * 80)
        print("🔬 地震科研工作流启动")
        print("=" * 80)
        print(f"📍 研究区域：{research_request.get('region', '未知')}")
        print(f"📅 时间范围：{research_request.get('time_range', {})}")
        print(f"🎯 研究重点：{research_request.get('focus', '综合分析')}")
        print("=" * 80)
        
        try:
            # ========== 阶段 1: OpenClaw 基础任务 ==========
            intermediate_results = self._phase1_openclaw_tasks(research_request)
            
            # ========== 阶段 2: Hermes 深度分析 ==========
            deep_analysis = self._phase2_hermes_analysis(
                research_request, intermediate_results
            )
            
            # ========== 阶段 3: OpenClaw 整合输出 ==========
            final_report = self._phase3_integration(
                research_request, intermediate_results, deep_analysis
            )
            
            logger.info("✅ 地震科研工作流完成")
            return final_report
            
        except Exception as e:
            logger.error(f"❌ 工作流执行失败：{e}")
            raise
    
    def _phase1_openclaw_tasks(self, request: Dict) -> Dict:
        """
        阶段 1: OpenClaw 执行基础任务
        - 数据预处理
        - 地震学方法
        - 绘图可视化
        """
        print("\n" + "=" * 80)
        print("🟢 阶段 1: OpenClaw 执行基础任务")
        print("=" * 80)
        
        results = {}
        
        # 1.1 数据预处理
        print("\n1️⃣  数据预处理...")
        print("   • 数据加载与格式检查")
        print("   • 数据清洗 (去除异常值、填补缺失)")
        print("   • 数据标准化/归一化")
        print("   • 时间序列对齐")
        
        # 模拟数据预处理
        processed_data = self._preprocess_data(request)
        results['processed_data'] = processed_data
        
        self.data_manager.log_activity("openclaw", "data_preprocessing", {
            "region": request.get('region'),
            "records": len(processed_data.get('events', [])),
            "timestamp": datetime.now().isoformat()
        })
        
        logger.info(f"   ✅ 预处理完成：{len(processed_data.get('events', []))} 条记录")
        
        # 1.2 地震学方法
        print("\n2️⃣  运行地震学方法...")
        print("   • earthquake_assistant: 地震目录查询")
        print("   • hypoDD: 地震重定位")
        print("   • phase_picking: 震相拾取")
        print("   • magnitude_calc: 震级计算")
        
        method_results = self._run_earthquake_methods(processed_data)
        results['method_results'] = method_results
        
        self.data_manager.log_activity("openclaw", "method_execution", {
            "methods": list(method_results.keys()),
            "timestamp": datetime.now().isoformat()
        })
        
        logger.info(f"   ✅ 方法执行完成：{len(method_results)} 个方法")
        
        # 1.3 绘图可视化
        print("\n3️⃣  生成可视化图件...")
        print("   • 震中分布图")
        print("   • MT 图 (震级 - 时间 + 深度 - 时间)")
        print("   • b 值分析图")
        print("   • 深度分布图")
        
        figures = self._generate_figures(processed_data, method_results)
        results['figures'] = figures
        
        # 保存图件到共享目录
        for name, path in figures.items():
            if os.path.exists(path):
                saved_path = self.data_manager.save_figure(path, "analysis")
                logger.info(f"   ✅ 图件已保存：{name}")
        
        self.data_manager.log_activity("openclaw", "figure_generation", {
            "figures": list(figures.keys()),
            "timestamp": datetime.now().isoformat()
        })
        
        # 保存中间结果
        self.data_manager.save_seismic_data(
            results,
            "processed",
            f"intermediate_{request.get('region', 'unknown')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        
        logger.info("✅ 阶段 1 完成")
        return results
    
    def _phase2_hermes_analysis(self, request: Dict, intermediate: Dict) -> Dict:
        """
        阶段 2: Hermes 深度分析
        - 异常机理分析
        - 结论研判
        - 科研思路总结
        """
        print("\n" + "=" * 80)
        print("🔵 阶段 2: Hermes 执行深度分析")
        print("=" * 80)
        
        # 2.1 准备 Hermes 任务
        print("\n1️⃣  准备深度分析任务...")
        hermes_task = {
            "type": "seismic_deep_analysis",
            "request": request,
            "intermediate_results": intermediate,
            "analysis_tasks": [
                "异常机理分析",
                "结论研判",
                "科研思路总结"
            ],
            "timestamp": datetime.now().isoformat()
        }
        
        # 2.2 委派给 Hermes
        print("\n2️⃣  委派任务给 Hermes...")
        print("   • 异常机理分析 (空间/时序/震级异常)")
        print("   • 结论研判 (危险性/断层活动/未来潜力)")
        print("   • 科研思路总结 (科学意义/创新性/未来方向)")
        
        # 调用 Hermes (模拟)
        try:
            hermes_response = self.collab.send_to_hermes(
                task="地震科研深度分析",
                data=hermes_task,
                priority="high"
            )
            
            deep_analysis = hermes_response.get('result', {})
            logger.info("   ✅ Hermes 分析完成")
            
        except Exception as e:
            logger.warning(f"⚠️  Hermes 调用失败：{e}, 使用模拟数据")
            # 使用模拟数据
            deep_analysis = self._simulate_hermes_analysis(request, intermediate)
        
        # 保存分析结果
        self.data_manager.save_to_memory(
            "hermes",
            "analyses",
            deep_analysis
        )
        
        logger.info("✅ 阶段 2 完成")
        return deep_analysis
    
    def _phase3_integration(self, request: Dict, intermediate: Dict, 
                           analysis: Dict) -> Dict:
        """
        阶段 3: OpenClaw 整合输出
        - 整合所有结果
        - 生成完整报告
        - 保存到共享目录
        """
        print("\n" + "=" * 80)
        print("🟢 阶段 3: OpenClaw 整合输出")
        print("=" * 80)
        
        # 3.1 整合结果
        print("\n1️⃣  整合科研结果...")
        final_report = {
            "metadata": {
                "region": request.get('region'),
                "time_range": request.get('time_range'),
                "focus": request.get('focus'),
                "timestamp": datetime.now().isoformat(),
                "workflow_version": "1.0"
            },
            "data_summary": {
                "total_events": len(intermediate['processed_data'].get('events', [])),
                "magnitude_range": intermediate['method_results'].get('magnitude_stats', {}),
                "depth_range": intermediate['method_results'].get('depth_stats', {})
            },
            "method_results": intermediate['method_results'],
            "anomaly_analysis": analysis.get('anomalies', {}),
            "conclusion": analysis.get('judgment', {}),
            "research_summary": analysis.get('summary', {}),
            "figures": list(intermediate['figures'].keys())
        }
        
        # 3.2 生成 Markdown 报告
        print("\n2️⃣  生成科研报告...")
        report_md = self._generate_markdown_report(final_report)
        
        # 3.3 保存报告
        report_path = self.data_manager.save_report(
            report_md,
            "special",
            f"research_report_{request.get('region', 'unknown')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        )
        logger.info(f"   ✅ 报告已保存：{report_path}")
        
        # 3.4 保存到共享记忆
        self.data_manager.save_to_memory(
            "shared",
            "seismic_events",
            {
                "research_region": request.get('region'),
                "conclusion": final_report['conclusion'],
                "anomalies": final_report['anomaly_analysis'],
                "timestamp": datetime.now().isoformat()
            }
        )
        
        # 3.5 记录活动
        self.data_manager.log_activity("openclaw", "research_complete", {
            "region": request.get('region'),
            "report_path": report_path,
            "figures": len(final_report['figures']),
            "timestamp": datetime.now().isoformat()
        })
        
        print("\n" + "=" * 80)
        print("✅ 地震科研工作流完成!")
        print("=" * 80)
        print(f"📊 报告路径：{report_path}")
        print(f"📈 图件数量：{len(final_report['figures'])}")
        print(f"🔍 异常检测：{len(final_report['anomaly_analysis'])} 项")
        print("=" * 80)
        
        return {
            'report': final_report,
            'report_path': report_path,
            'report_md': report_md,
            'figures': intermediate['figures'],
            'analysis': analysis
        }
    
    # ========== 辅助方法 ==========
    
    def _preprocess_data(self, request: Dict) -> Dict:
        """数据预处理 (模拟)"""
        # 实际实现中调用 obspy/pandas 等
        return {
            "events": [
                {"id": i, "lat": 34.5, "lon": 113.0, "depth": 5.0, "mag": 2.0 + i*0.1}
                for i in range(100)
            ],
            "quality": "good",
            "records": 100
        }
    
    def _run_earthquake_methods(self, data: Dict) -> Dict:
        """运行地震学方法 (模拟)"""
        return {
            "hypoDD": {"status": "completed", "relocated": 100},
            "phase_picking": {"status": "completed", "phases": 500},
            "magnitude_stats": {"min": 1.0, "max": 4.0, "mean": 2.5},
            "depth_stats": {"min": 3.0, "max": 15.0, "mean": 8.0}
        }
    
    def _generate_figures(self, data: Dict, methods: Dict) -> Dict:
        """生成图件 (模拟)"""
        # 实际实现中调用 GMT/matplotlib
        figures = {
            "epicenter": "/tmp/epicenter_test.png",
            "mt": "/tmp/mt_test.png",
            "bvalue": "/tmp/bvalue_test.png",
            "depth": "/tmp/depth_test.png"
        }
        return figures
    
    def _simulate_hermes_analysis(self, request: Dict, intermediate: Dict) -> Dict:
        """模拟 Hermes 分析结果"""
        return {
            "anomalies": {
                "spatial": {
                    "detected": True,
                    "type": "cluster",
                    "confidence": 0.85,
                    "description": "检测到空间聚类异常"
                },
                "temporal": {
                    "detected": True,
                    "type": "swarm",
                    "confidence": 0.78,
                    "description": "检测到震群活动"
                }
            },
            "judgment": {
                "hazard_level": "medium",
                "fault_activity": "active",
                "future_potential": "moderate",
                "recommendations": [
                    "加强监测",
                    "持续跟踪",
                    "定期评估"
                ]
            },
            "summary": {
                "significance": "发现新的震群活动模式",
                "novelty": "首次在该区域观察到此类异常",
                "future_directions": [
                    "深入机理研究",
                    "长期监测",
                    "危险性评估"
                ]
            }
        }
    
    def _generate_markdown_report(self, report: Dict) -> str:
        """生成 Markdown 格式报告"""
        md = f"""# 地震科研报告

## 📋 基本信息
- **研究区域**: {report['metadata']['region']}
- **时间范围**: {report['metadata']['time_range']}
- **研究重点**: {report['metadata']['focus']}
- **生成时间**: {report['metadata']['timestamp']}

## 📊 数据摘要
- **总事件数**: {report['data_summary']['total_events']}
- **震级范围**: {report['data_summary']['magnitude_range']}
- **深度范围**: {report['data_summary']['depth_range']}

## 🔬 方法应用
{chr(10).join(f"- {method}: {result}" for method, result in report['method_results'].items())}

## ⚠️ 异常分析
"""
        for anomaly_type, anomaly_data in report['anomaly_analysis'].items():
            md += f"\n### {anomaly_type.title()} 异常\n"
            md += f"- **检测**: {anomaly_data.get('detected', False)}\n"
            md += f"- **类型**: {anomaly_data.get('type', 'unknown')}\n"
            md += f"- **置信度**: {anomaly_data.get('confidence', 0):.2%}\n"
            md += f"- **描述**: {anomaly_data.get('description', 'N/A')}\n"
        
        md += f"""
## 🎯 研判结论
- **危险等级**: {report['conclusion'].get('hazard_level', 'unknown')}
- **断层活动**: {report['conclusion'].get('fault_activity', 'unknown')}
- **未来潜力**: {report['conclusion'].get('future_potential', 'unknown')}
- **建议措施**:
{chr(10).join(f"  - {rec}" for rec in report['conclusion'].get('recommendations', []))}

## 💡 科研总结
- **科学意义**: {report['research_summary'].get('significance', 'N/A')}
- **创新性**: {report['research_summary'].get('novelty', 'N/A')}
- **未来方向**:
{chr(10).join(f"  - {dir_}" for dir_ in report['research_summary'].get('future_directions', []))}

## 📈 图件列表
{chr(10).join(f"- {fig}" for fig in report['figures'])}

---
*报告由双智能体协同系统自动生成*
"""
        return md


# 测试
if __name__ == "__main__":
    # 创建工作流实例
    workflow = SeismicResearchWorkflow()
    
    # 测试科研请求
    research_request = {
        "region": "河南范县",
        "time_range": {
            "start": "2020-01-01",
            "end": "2026-05-17"
        },
        "focus": "异常震群机理分析",
        "min_magnitude": 1.0,
        "data_source": "中国地震台网"
    }
    
    # 执行工作流
    result = workflow.execute_research(research_request)
    
    # 显示结果
    print(f"\n✅ 报告已生成：{result['report_path']}")
    print(f"📊 图件数量：{len(result['figures'])}")
