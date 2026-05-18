#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
双智能体协同框架 - OpenClaw (主控) ↔ Hermes (科研参谋)
"""
import json
import os
import sys
import uuid
from datetime import datetime
from typing import Dict, Any, Optional
import requests
from dataclasses import dataclass, asdict

@dataclass
class CollaborationMessage:
    """协同消息格式"""
    msg_id: str
    msg_type: str  # task_request, task_response, status_update, data_exchange
    session_id: str
    source: str  # openclaw, hermes
    target: str  # openclaw, hermes
    payload: Dict[str, Any]
    timestamp: str
    priority: str = "normal"
    
    def to_dict(self):
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data):
        return cls(**data)

class CollaborationFramework:
    """双智能体协同框架"""
    
    def __init__(self, role: str = "openclaw"):
        """
        初始化协同框架
        
        Args:
            role: "openclaw" (主控) 或 "hermes" (参谋)
        """
        self.role = role
        self.session_id = str(uuid.uuid4())
        
        # API 配置
        self.config = self._load_config()
        
        # 共享目录
        self.shared_dir = "/home/yr/.openclaw/workspace/shared"
        self.temp_dir = "/tmp/openclaw_hermes_shared"
        os.makedirs(self.shared_dir, exist_ok=True)
        os.makedirs(self.temp_dir, exist_ok=True)
        
        print(f"✅ {role.upper()} 协同框架初始化完成")
        print(f"   Session ID: {self.session_id}")
        print(f"   共享目录：{self.shared_dir}")
    
    def _load_config(self) -> Dict[str, Any]:
        """加载配置"""
        config_path = "/home/yr/.openclaw/workspace/collaboration_config.json"
        
        default_config = {
            "openclaw_api": {
                "host": "127.0.0.1",
                "port": 8000,
                "websocket": "ws://127.0.0.1:8000"
            },
            "hermes_api": {
                "host": "127.0.0.1",
                "port": 8001,
                "websocket": "ws://127.0.0.1:8001"
            },
            "auth": {
                "openclaw_token": "oc_dev_token_2026",
                "hermes_token": "hm_dev_token_2026"
            },
            "shared": {
                "workspace": "/home/yr/.openclaw/workspace/shared",
                "temp": "/tmp/openclaw_hermes_shared"
            }
        }
        
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # 保存默认配置
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(default_config, f, indent=2, ensure_ascii=False)
            return default_config
    
    def create_message(self, msg_type: str, payload: Dict[str, Any], 
                      priority: str = "normal") -> CollaborationMessage:
        """创建协同消息"""
        return CollaborationMessage(
            msg_id=str(uuid.uuid4()),
            msg_type=msg_type,
            session_id=self.session_id,
            source=self.role,
            target="hermes" if self.role == "openclaw" else "openclaw",
            payload=payload,
            timestamp=datetime.now().isoformat(),
            priority=priority
        )
    
    def send_to_hermes(self, task: str, data: Optional[Dict] = None, 
                      priority: str = "normal") -> Dict[str, Any]:
        """
        OpenClaw → Hermes: 发送任务
        
        Args:
            task: 任务描述
            data: 任务数据
            priority: 优先级 (high, normal, low)
            
        Returns:
            Hermes 的响应
        """
        if self.role != "openclaw":
            raise RuntimeError("只有 OpenClaw 可以发送任务给 Hermes")
        
        msg = self.create_message(
            msg_type="task_request",
            payload={
                "task": task,
                "data": data or {},
                "requested_by": "user",
                "session_info": {
                    "workspace": self.shared_dir,
                    "temp_dir": self.temp_dir
                }
            },
            priority=priority
        )
        
        print(f"📤 OpenClaw → Hermes: {task}")
        
        # 方案 1: 使用 sessions_spawn (推荐)
        try:
            from openclaw import sessions_spawn
            
            attachments = []
            if data:
                # 保存数据到共享目录
                data_file = os.path.join(self.temp_dir, f"data_{msg.msg_id}.json")
                with open(data_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                
                attachments.append({
                    "name": f"task_data_{msg.msg_id}.json",
                    "content": json.dumps(data, ensure_ascii=False),
                    "mimeType": "application/json"
                })
            
            #  Spawn Hermes session
            result = sessions_spawn(
                agentId="hermes",
                task=f"【科研任务】{task}\n\n会话 ID: {self.session_id}\n消息 ID: {msg.msg_id}",
                mode="session",
                thread=True,
                attachments=attachments,
                timeoutSeconds=300
            )
            
            print(f"📥 Hermes → OpenClaw: 任务已提交")
            return {
                "status": "success",
                "msg_id": msg.msg_id,
                "session_id": self.session_id,
                "result": result
            }
            
        except ImportError:
            print("⚠️  openclaw sessions_spawn 不可用，使用 HTTP API")
            # 方案 2: 使用 HTTP API
            return self._send_http(msg)
        except Exception as e:
            print(f"❌ 发送失败：{e}")
            return {"status": "error", "error": str(e)}
    
    def _send_http(self, msg: CollaborationMessage) -> Dict[str, Any]:
        """使用 HTTP API 发送消息"""
        try:
            hermes_url = f"http://{self.config['hermes_api']['host']}:{self.config['hermes_api']['port']}/api/task"
            
            response = requests.post(
                hermes_url,
                json=msg.to_dict(),
                headers={
                    "Authorization": f"Bearer {self.config['auth']['hermes_token']}",
                    "Content-Type": "application/json"
                },
                timeout=30
            )
            
            if response.status_code == 200:
                print(f"📥 Hermes → OpenClaw: {response.json()}")
                return response.json()
            else:
                return {"status": "error", "error": f"HTTP {response.status_code}"}
                
        except Exception as e:
            return {"status": "error", "error": str(e)}
    
    def receive_from_hermes(self, result_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        OpenClaw ← Hermes: 接收结果
        
        Args:
            result_data: Hermes 返回的结果
            
        Returns:
            处理后的结果
        """
        if self.role != "openclaw":
            raise RuntimeError("只有 OpenClaw 可以接收 Hermes 结果")
        
        print(f"📥 Hermes → OpenClaw: 接收结果")
        
        # 保存结果到共享目录
        result_file = os.path.join(self.shared_dir, f"result_{self.session_id}.json")
        with open(result_file, 'w', encoding='utf-8') as f:
            json.dump(result_data, f, ensure_ascii=False, indent=2)
        
        return {
            "status": "received",
            "session_id": self.session_id,
            "result_file": result_file,
            "data": result_data
        }
    
    def send_to_openclaw(self, result: Dict[str, Any], 
                        task_status: str = "completed") -> Dict[str, Any]:
        """
        Hermes → OpenClaw: 返回结果
        
        Args:
            result: 任务结果
            task_status: 任务状态 (completed, failed, partial)
            
        Returns:
            OpenClaw 的确认
        """
        if self.role != "hermes":
            raise RuntimeError("只有 Hermes 可以返回结果给 OpenClaw")
        
        msg = self.create_message(
            msg_type="task_response",
            payload={
                "result": result,
                "status": task_status,
                "completed_at": datetime.now().isoformat()
            }
        )
        
        print(f"📤 Hermes → OpenClaw: 任务完成")
        
        # 保存结果到共享目录
        result_file = os.path.join(self.shared_dir, f"hermes_result_{msg.msg_id}.json")
        with open(result_file, 'w', encoding='utf-8') as f:
            json.dump(msg.to_dict(), f, ensure_ascii=False, indent=2)
        
        return {
            "status": "sent",
            "msg_id": msg.msg_id,
            "result_file": result_file
        }
    
    def share_file(self, file_path: str, description: str = "") -> str:
        """
        共享文件到对方
        
        Args:
            file_path: 文件路径
            description: 文件描述
            
        Returns:
            共享后的文件路径
        """
        import shutil
        
        filename = os.path.basename(file_path)
        shared_path = os.path.join(self.shared_dir, filename)
        
        # 复制文件到共享目录
        shutil.copy2(file_path, shared_path)
        
        # 记录共享信息
        share_record = {
            "original_path": file_path,
            "shared_path": shared_path,
            "description": description,
            "shared_by": self.role,
            "timestamp": datetime.now().isoformat(),
            "session_id": self.session_id
        }
        
        record_file = os.path.join(self.shared_dir, f"share_{uuid.uuid4().hex}.json")
        with open(record_file, 'w', encoding='utf-8') as f:
            json.dump(share_record, f, ensure_ascii=False, indent=2)
        
        print(f"📁 文件已共享：{filename}")
        return shared_path
    
    def log_collaboration(self, event: str, details: Dict[str, Any] = None):
        """记录协同事件"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "role": self.role,
            "session_id": self.session_id,
            "event": event,
            "details": details or {}
        }
        
        log_file = f"/home/yr/.openclaw/workspace/logs/collaboration_{self.role}.log"
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")


def main():
    """测试协同框架"""
    print("=" * 70)
    print("  双智能体协同框架测试")
    print("=" * 70)
    
    # 测试 1: 初始化 OpenClaw
    print("\n1️⃣  初始化 OpenClaw (主控中枢)")
    openclaw = CollaborationFramework(role="openclaw")
    
    # 测试 2: 初始化 Hermes
    print("\n2️⃣  初始化 Hermes (科研参谋)")
    hermes = CollaborationFramework(role="hermes")
    
    # 测试 3: OpenClaw 发送任务给 Hermes
    print("\n3️⃣  OpenClaw → Hermes: 发送测试任务")
    test_task = "分析测试地震数据并生成统计报告"
    test_data = {
        "region": "河南",
        "time_range": "近一周",
        "min_magnitude": 1.0
    }
    
    result = openclaw.send_to_hermes(test_task, test_data)
    print(f"   响应：{json.dumps(result, indent=2, ensure_ascii=False)[:200]}")
    
    # 测试 4: Hermes 返回结果
    print("\n4️⃣  Hermes → OpenClaw: 返回测试结果")
    test_result = {
        "analysis": "测试分析结果",
        "statistics": {
            "event_count": 10,
            "max_magnitude": 3.5,
            "avg_depth": 8.2
        },
        "figures": [
            "/tmp/test_epicenter.png",
            "/tmp/test_mt.png"
        ]
    }
    
    response = hermes.send_to_openclaw(test_result)
    print(f"   响应：{response}")
    
    # 测试 5: OpenClaw 接收结果
    print("\n5️⃣  OpenClaw: 接收并处理结果")
    received = openclaw.receive_from_hermes(test_result)
    print(f"   结果已保存到：{received['result_file']}")
    
    # 测试 6: 文件共享
    print("\n6️⃣  文件共享测试")
    if os.path.exists("/home/yr/.openclaw/workspace/COLLABORATION_MODE.md"):
        shared_path = openclaw.share_file(
            "/home/yr/.openclaw/workspace/COLLABORATION_MODE.md",
            "协同模式配置文档"
        )
        print(f"   共享路径：{shared_path}")
    
    print("\n" + "=" * 70)
    print("  ✅ 协同框架测试完成!")
    print("=" * 70)
    
    print("\n📝 使用说明:")
    print("  1. OpenClaw 调用：framework = CollaborationFramework(role='openclaw')")
    print("  2. 发送任务：framework.send_to_hermes(task, data)")
    print("  3. Hermes 返回：framework.send_to_openclaw(result)")
    print("  4. 文件共享：framework.share_file(file_path, description)")


if __name__ == "__main__":
    main()
