#!/usr/bin/env python3
"""
OpenClaw-Hermes协同配置加载器
自动检测并加载OpenClaw协同配置 - v2.0
"""
import json
import os
from pathlib import Path

OPENCLAW_COLLAB_DIR = Path("/home/yr/.openclaw/workspace")
COLLAB_ACTIVE_FILE = OPENCLAW_COLLAB_DIR / "collaboration_active.json"
COLLAB_CONFIG_FILE = OPENCLAW_COLLAB_DIR / "collaboration_config.json"
SHARED_DIR = OPENCLAW_COLLAB_DIR / "shared"
LOGS_DIR = OPENCLAW_COLLAB_DIR / "logs"
MEMORY_DIR = OPENCLAW_COLLAB_DIR / "memory"

def check_collaboration_status():
    """检查协同配置状态"""
    result = {
        "collaboration_active": False,
        "openclaw_configured": False,
        "hermes_configured": True,
        "shared_resources_accessible": False,
        "message": ""
    }

    if not OPENCLAW_COLLAB_DIR.exists():
        result["message"] = "OpenClaw工作空间不存在"
        return result

    result["openclaw_configured"] = True

    if COLLAB_ACTIVE_FILE.exists():
        try:
            with open(COLLAB_ACTIVE_FILE) as f:
                config = json.load(f)
                if config.get("status") == "active" and config.get("mode") == "dual_agent":
                    result["collaboration_active"] = True
                    result["version"] = config.get("version", "1.0")
                    result["deployed_at"] = config.get("deployed_at", "")
                    result["roles"] = config.get("roles", {})
                    result["task_routing"] = config.get("task_routing", {})
                    result["api_interconnect"] = config.get("api_interconnect", {})
                    result["security_policy"] = config.get("security_policy", {})
                    result["workflow"] = config.get("workflow", {})
                    result["hermes_optimization"] = config.get("hermes_optimization", {})
        except Exception as e:
            result["message"] = f"配置读取失败: {e}"
            return result
    else:
        result["message"] = "协同配置文件不存在"
        return result

    if SHARED_DIR.exists() and os.access(SHARED_DIR, os.R_OK):
        result["shared_resources_accessible"] = True
        result["shared_paths"] = {
            "shared": str(SHARED_DIR),
            "seismic_data": str(SHARED_DIR / "seismic_data"),
            "figures": str(SHARED_DIR / "figures"),
            "reports": str(SHARED_DIR / "reports"),
            "logs": str(LOGS_DIR),
            "memory": str(MEMORY_DIR)
        }

    if result["collaboration_active"]:
        result["message"] = "✅ 协同配置已就绪，双智能体协同工作已启用"
    else:
        result["message"] = "⚠️ 协同配置未激活"

    return result

def load_collaboration_context():
    """加载协同上下文供Hermes使用"""
    status = check_collaboration_status()

    if not status["collaboration_active"]:
        return None

    context = {
        "system": "dual_agent_collaboration",
        "version": status.get("version", "1.0"),
        "deployed_at": status.get("deployed_at", ""),
        "role": "hermes",
        "role_description": status.get("roles", {}).get("hermes", "科研参谋"),
        "openclaw_role": status.get("roles", {}).get("openclaw", "主控中枢"),
        "task_routing": {
            "hermes_tasks": status.get("task_routing", {}).get("hermes_tasks", []),
            "openclaw_tasks": status.get("task_routing", {}).get("openclaw_tasks", []),
            "trigger_keywords": status.get("task_routing", {}).get("trigger_keywords", {})
        },
        "api_interconnect": status.get("api_interconnect", {}),
        "security_policy": status.get("security_policy", {}),
        "shared_resources": status.get("shared_paths", {}),
        "workflow": status.get("workflow", {}),
        "hermes_optimization": status.get("hermes_optimization", {}),
        "core_principles": {
            "data_authenticity_first": True,
            "mandatory_data_source": "earthquake_assistant",
            "tool_transparency_required": True
        },
        "status": status
    }

    return context

def get_shared_data(data_type="latest"):
    """获取共享数据"""
    if not SHARED_DIR.exists():
        return {"error": "共享目录不存在"}

    data_file = None
    if data_type == "seismic":
        seismic_dir = SHARED_DIR / "seismic_data"
        if seismic_dir.exists():
            processed_dir = seismic_dir / "processed"
            if processed_dir.exists():
                files = list(processed_dir.glob("*.json"))
                if files:
                    data_file = max(files, key=lambda p: p.stat().st_mtime)
    elif data_type == "results":
        result_files = list(SHARED_DIR.glob("*result*.json"))
        if result_files:
            data_file = max(result_files, key=lambda p: p.stat().st_mtime)

    if data_file and data_file.exists():
        with open(data_file) as f:
            return {"data_file": str(data_file), "content": json.load(f)}

    return {"message": "未找到共享数据"}

def route_task(task_description):
    """根据任务描述自动路由任务"""
    status = check_collaboration_status()
    if not status["collaboration_active"]:
        return {"error": "协同未激活", "route_to": "openclaw"}

    keywords = status.get("task_routing", {}).get("trigger_keywords", {})
    hermes_keywords = keywords.get("hermes", [])
    openclaw_keywords = keywords.get("openclaw", [])

    task_lower = task_description.lower()

    for keyword in hermes_keywords:
        if keyword in task_lower:
            return {
                "route_to": "hermes",
                "reason": f"检测到Hermes触发关键词: {keyword}",
                "description": "任务需要深度分析或科研研判"
            }

    for keyword in openclaw_keywords:
        if keyword in task_lower:
            return {
                "route_to": "openclaw",
                "reason": f"检测到OpenClaw触发关键词: {keyword}",
                "description": "任务属于OpenClaw职责范围"
            }

    return {
        "route_to": "openclaw",
        "reason": "未匹配到特定关键词",
        "description": "默认路由到OpenClaw处理"
    }

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        command = sys.argv[1]
        if command == "status":
            result = check_collaboration_status()
            print(json.dumps(result, ensure_ascii=False, indent=2))
        elif command == "context":
            ctx = load_collaboration_context()
            print(json.dumps(ctx, ensure_ascii=False, indent=2) if ctx else "No collaboration context available")
        elif command == "shared":
            data_type = sys.argv[2] if len(sys.argv) > 2 else "latest"
            result = get_shared_data(data_type)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        elif command == "route":
            task = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""
            result = route_task(task)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            status = check_collaboration_status()
            print(json.dumps(status, ensure_ascii=False, indent=2))
    else:
        status = check_collaboration_status()
        print(json.dumps(status, ensure_ascii=False, indent=2))
