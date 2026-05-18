#!/usr/bin/env python3
"""
协同状态感知器 - v2.0
每次Hermes启动时自动检测协同配置
"""
import json
import os
from pathlib import Path

def check_and_announce():
    """检测协同状态并在Hermes启动时通知"""
    openclaw_dir = Path("/home/yr/.openclaw/workspace")
    collab_file = openclaw_dir / "collaboration_active.json"

    if not openclaw_dir.exists():
        return {
            "collaboration_detected": False,
            "message": "未检测到OpenClaw工作空间"
        }

    if not collab_file.exists():
        return {
            "collaboration_detected": False,
            "message": "OpenClaw协同配置文件不存在"
        }

    try:
        with open(collab_file) as f:
            config = json.load(f)

        if config.get("status") != "active":
            return {
                "collaboration_detected": False,
                "message": "OpenClaw协同未激活"
            }

        roles = config.get("roles", {})
        task_routing = config.get("task_routing", {})
        api_interconnect = config.get("api_interconnect", {})
        security_policy = config.get("security_policy", {})
        workflow = config.get("workflow", {})

        return {
            "collaboration_detected": True,
            "version": config.get("version", "1.0"),
            "deployed_at": config.get("deployed_at", ""),
            "mode": config.get("mode", "unknown"),
            "my_role": roles.get("hermes", "未定义"),
            "openclaw_role": roles.get("openclaw", "未定义"),
            "assigned_tasks": task_routing.get("hermes_tasks", []),
            "openclaw_tasks": task_routing.get("openclaw_tasks", []),
            "api_enabled": api_interconnect.get("enabled", False),
            "cross_call_enabled": api_interconnect.get("cross_call_enabled", False),
            "network_isolation": security_policy.get("network_isolation", False),
            "workflow_enabled": workflow.get("seismic_research", {}).get("enabled", False),
            "message": "✅ 检测到OpenClaw协同配置激活！"
        }

    except Exception as e:
        return {
            "collaboration_detected": False,
            "error": str(e)
        }

def print_status():
    """打印友好的状态信息"""
    result = check_and_announce()
    
    print("\n" + "="*60)
    print("  OpenClaw-Hermes 协同状态检测")
    print("="*60)
    
    if result["collaboration_detected"]:
        print(f"\n✅ 协同状态: 已激活")
        print(f"   版本: {result.get('version', '1.0')}")
        print(f"   部署时间: {result.get('deployed_at', '未知')}")
        print(f"   模式: {result.get('mode', 'dual_agent')}")
        
        print("\n📌 角色定义:")
        print(f"   Hermes: {result.get('my_role', '科研参谋')}")
        print(f"   OpenClaw: {result.get('openclaw_role', '主控中枢')}")
        
        print("\n🔄 API互通:")
        print(f"   状态: {'已启用' if result.get('api_enabled') else '未启用'}")
        print(f"   互相调用: {'允许' if result.get('cross_call_enabled') else '禁止'}")
        
        print("\n🛡️ 安全策略:")
        print(f"   网络隔离: {'已启用' if result.get('network_isolation') else '未启用'}")
        
        print("\n📋 Hermes负责任务:")
        for task in result.get("assigned_tasks", []):
            print(f"   • {task}")
        
        print("\n📋 OpenClaw负责任务:")
        for task in result.get("openclaw_tasks", []):
            print(f"   • {task}")
            
        print("\n✅ 协同系统就绪，可以开始工作！")
    else:
        print(f"\n❌ 协同状态: 未检测到")
        print(f"   原因: {result.get('message', '未知')}")
        if "error" in result:
            print(f"   错误: {result['error']}")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "json":
        result = check_and_announce()
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_status()
