"""
ML Pipeline - 机器学习训练优化框架

一个模块化的机器学习训练和优化框架，提供数据增强、模型训练、评估和部署功能。
"""

__version__ = "1.0.0"
__author__ = "ML Pipeline Team"

from ml_pipeline.config import ConfigManager
from ml_pipeline.data import DataAnalyzer, DataAugmenter
from ml_pipeline.models import ModelBuilder
from ml_pipeline.training import Trainer
from ml_pipeline.evaluation import Evaluator
from ml_pipeline.deployment import Deployer
from ml_pipeline.utils import (
    setup_logging,
    save_json,
    load_json,
    format_time,
    MetricsCalculator,
)

__all__ = [
    "ConfigManager",
    "DataAnalyzer",
    "DataAugmenter",
    "ModelBuilder",
    "Trainer",
    "Evaluator",
    "Deployer",
    "setup_logging",
    "save_json",
    "load_json",
    "format_time",
    "MetricsCalculator",
]
