"""
模型构建器

提供模型加载、配置和优化功能。
"""

import os
from typing import Tuple, Dict, Any, Optional


class ModelBuilder:
    """模型构建器类"""

    AVAILABLE_MODELS = {
        "gpt2": "gpt2",
        "gpt2-medium": "gpt2-medium",
        "gpt2-large": "gpt2-large",
        "distilgpt2": "distilgpt2",
    }

    MODEL_CONFIGS = {
        "gpt2": {
            "max_length": 512,
            "batch_size": 8,
            "learning_rate": 5e-5,
            "epochs": 3,
        },
        "gpt2-medium": {
            "max_length": 512,
            "batch_size": 8,
            "learning_rate": 4e-5,
            "epochs": 3,
        },
        "gpt2-large": {
            "max_length": 512,
            "batch_size": 6,
            "learning_rate": 3e-5,
            "epochs": 4,
        },
        "distilgpt2": {
            "max_length": 512,
            "batch_size": 16,
            "learning_rate": 3e-5,
            "epochs": 4,
        },
    }

    def __init__(self, use_cuda: bool = True):
        """
        初始化模型构建器

        Args:
            use_cuda: 是否使用 CUDA
        """
        self.use_cuda = use_cuda
        self.model = None
        self.tokenizer = None

    def build_model(
        self, model_name: str = "gpt2", dropout: float = 0.1, attention_dropout: float = 0.1, use_mock: bool = False
    ) -> Tuple[Any, Any]:
        """
        构建优化的模型

        Args:
            model_name: 模型名称
            dropout: Dropout 比率
            attention_dropout: Attention Dropout 比率
            use_mock: 是否强制使用模拟模型（用于资源受限环境）

        Returns:
            (model, tokenizer) 元组
        """
        # 选择模型
        if model_name not in self.AVAILABLE_MODELS:
            print(f"警告：模型 '{model_name}' 不在可用列表中，使用默认模型 gpt2")
            model_name = "gpt2"

        model_path = self.AVAILABLE_MODELS[model_name]
        print(f"构建模型：{model_name} ({model_path})")

        # 如果强制使用模拟模式
        if use_mock:
            print("使用模拟模型（测试/资源受限模式）")
            model, tokenizer = self._create_mock_model(dropout, attention_dropout)
            self.model = model
            self.tokenizer = tokenizer
            return self.model, self.tokenizer

        try:
            # 尝试加载真实模型
            from transformers import AutoModelForCausalLM, AutoTokenizer
            import torch

            print("正在加载真实模型...")
            model = AutoModelForCausalLM.from_pretrained(model_path)
            tokenizer = AutoTokenizer.from_pretrained(model_path)

            # 添加 pad_token（如果不存在）
            if tokenizer.pad_token is None:
                tokenizer.pad_token = tokenizer.eos_token

            # 优化模型配置
            model.config.dropout = dropout
            model.config.attention_dropout = attention_dropout

            # 移至 GPU（如果可用）
            if self.use_cuda and torch.cuda.is_available():
                model = model.to("cuda")
                print("模型已移至 GPU")
            else:
                print("使用 CPU 训练")

            self.model = model
            self.tokenizer = tokenizer

        except ImportError:
            print("transformers 库未安装，使用模拟模型")
            model, tokenizer = self._create_mock_model(dropout, attention_dropout)
            self.model = model
            self.tokenizer = tokenizer
        except MemoryError:
            print("内存不足，使用模拟模型")
            model, tokenizer = self._create_mock_model(dropout, attention_dropout)
            self.model = model
            self.tokenizer = tokenizer
        except Exception as e:
            print(f"模型加载失败：{e}")
            print("使用本地配置模拟模型构建")
            model, tokenizer = self._create_mock_model(dropout, attention_dropout)
            self.model = model
            self.tokenizer = tokenizer

        return self.model, self.tokenizer

    def _create_mock_model(
        self, dropout: float, attention_dropout: float
    ) -> Tuple[Any, Any]:
        """创建模拟模型用于测试"""

        class MockConfig:
            def __init__(self, dropout, attention_dropout):
                self.dropout = dropout
                self.attention_dropout = attention_dropout

        class MockModel:
            def __init__(self, dropout, attention_dropout):
                self.config = MockConfig(dropout, attention_dropout)

            def to(self, device):
                return self

        class MockTokenizer:
            def __init__(self):
                self.pad_token = "<pad>"
                self.eos_token = "<eos>"

        return MockModel(dropout, attention_dropout), MockTokenizer()

    def get_model_config(self, model_name: str = "gpt2") -> Dict[str, Any]:
        """
        获取模型配置

        Args:
            model_name: 模型名称

        Returns:
            模型配置字典
        """
        return self.MODEL_CONFIGS.get(model_name, self.MODEL_CONFIGS["gpt2"]).copy()

    def save_model(self, output_dir: str) -> str:
        """
        保存模型到指定目录

        Args:
            output_dir: 输出目录

        Returns:
            保存路径
        """
        if self.model is None or self.tokenizer is None:
            raise ValueError("模型尚未构建")

        os.makedirs(output_dir, exist_ok=True)

        try:
            self.model.save_pretrained(output_dir)
            self.tokenizer.save_pretrained(output_dir)
            print(f"模型已保存到：{output_dir}")
        except Exception as e:
            print(f"保存真实模型失败：{e}")
            # 保存模拟模型配置
            config_path = os.path.join(output_dir, "mock_model_config.json")
            import json

            with open(config_path, "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "model_type": "mock",
                        "config": {
                            "dropout": self.model.config.dropout,
                            "attention_dropout": self.model.config.attention_dropout,
                        },
                    },
                    f,
                    indent=2,
                )
            print(f"模拟模型配置已保存到：{config_path}")

        return output_dir

    def get_model_info(self) -> Dict[str, Any]:
        """获取模型信息"""
        if self.model is None:
            return {"status": "not_built"}

        info = {
            "status": "built",
            "type": type(self.model).__name__,
            "has_tokenizer": self.tokenizer is not None,
        }

        if hasattr(self.model, "config"):
            info["config"] = {
                "dropout": getattr(self.model.config, "dropout", None),
                "attention_dropout": getattr(self.model.config, "attention_dropout", None),
            }

        return info
