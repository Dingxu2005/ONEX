"""
配置管理器

提供统一的配置管理和验证功能。
"""

import json
import os
from typing import Dict, Any, Optional
from datetime import datetime


class ConfigManager:
    """配置管理器类"""

    DEFAULT_CONFIG = {
        "model_name": "gpt2",
        "data_path": "data/reasoning/processed/full_dataset.json",
        "output_dir": "./models/output",
        "epochs": 10,
        "batch_size": 8,
        "learning_rate": 5e-5,
        "max_length": 512,
        "use_hierarchical": True,
        "enable_early_stopping": True,
        "patience": 3,
        "use_cuda": True,
        "dropout": 0.1,
        "attention_dropout": 0.1,
    }

    def __init__(self, config_path: Optional[str] = None, **kwargs):
        """
        初始化配置管理器

        Args:
            config_path: 配置文件路径（可选）
            **kwargs: 额外的配置参数
        """
        self.config = self.DEFAULT_CONFIG.copy()
        
        if config_path and os.path.exists(config_path):
            self.load_from_file(config_path)
        
        # 用 kwargs 覆盖配置
        self.config.update(kwargs)
        
        # 确保输出目录存在
        os.makedirs(self.config["output_dir"], exist_ok=True)

    def get(self, key: str, default: Any = None) -> Any:
        """获取配置值"""
        return self.config.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """设置配置值"""
        self.config[key] = value

    def load_from_file(self, path: str) -> None:
        """从文件加载配置"""
        with open(path, "r", encoding="utf-8") as f:
            file_config = json.load(f)
            self.config.update(file_config)

    def save_to_file(self, path: str) -> None:
        """保存配置到文件"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)

    def validate(self) -> bool:
        """验证配置的有效性"""
        required_keys = ["model_name", "data_path", "output_dir", "epochs", "batch_size"]
        for key in required_keys:
            if key not in self.config:
                raise ValueError(f"缺少必需的配置项：{key}")
        
        # 验证数值范围
        if self.config["learning_rate"] <= 0:
            raise ValueError("学习率必须大于 0")
        if self.config["batch_size"] <= 0:
            raise ValueError("批大小必须大于 0")
        if self.config["epochs"] <= 0:
            raise ValueError("训练轮数必须大于 0")
        
        return True

    def to_dict(self) -> Dict[str, Any]:
        """将配置转换为字典"""
        return self.config.copy()

    def __repr__(self) -> str:
        return f"ConfigManager({self.config})"
