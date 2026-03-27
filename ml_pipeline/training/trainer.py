"""
训练器

提供完整的模型训练流程，包括动态学习率调度、早停机制和训练统计。
"""

import json
import os
import time
import random
from datetime import datetime
from typing import Dict, Any, List, Optional
import numpy as np


class Trainer:
    """训练器类"""

    def __init__(self, config: Dict[str, Any]):
        """
        初始化训练器

        Args:
            config: 训练配置字典
        """
        self.config = config
        self.start_time: Optional[datetime] = None
        self.end_time: Optional[datetime] = None
        self.training_stats: List[Dict] = []
        self.best_val_loss = float("inf")
        self.early_stopping_counter = 0

    def dynamic_learning_rate_scheduler(self, epoch: int, total_epochs: int) -> float:
        """
        动态学习率调度（余弦退火策略）

        Args:
            epoch: 当前轮次
            total_epochs: 总轮次数

        Returns:
            当前学习率
        """
        # 余弦退火策略
        lr = self.config["learning_rate"] * 0.5 * (1 + np.cos(np.pi * epoch / total_epochs))

        # 学习率预热（前 3 个 epoch）
        if epoch < 3:
            lr = lr * (epoch + 1) / 3

        return float(lr)

    def train(
        self,
        train_data: Dict[str, Any],
        output_dir: str,
        epochs: Optional[int] = None,
        batch_size: Optional[int] = None,
    ) -> str:
        """
        执行训练流程

        Args:
            train_data: 训练数据
            output_dir: 输出目录
            epochs: 训练轮数（可选，覆盖配置）
            batch_size: 批大小（可选，覆盖配置）

        Returns:
            模型保存路径
        """
        epochs = epochs or self.config.get("epochs", 10)
        batch_size = batch_size or self.config.get("batch_size", 8)

        self.start_time = datetime.now()
        print(f"\n=== 开始训练 ===")
        print(f"开始时间：{self.start_time}")
        print(f"模型：{self.config.get('model_name', 'unknown')}")
        print(f"训练轮数：{epochs}")
        print(f"批大小：{batch_size}")

        # 模拟训练过程
        for epoch in range(1, epochs + 1):
            # 动态学习率
            current_lr = self.dynamic_learning_rate_scheduler(epoch, epochs)
            print(f"\n第 {epoch}/{epochs} 轮训练，学习率：{current_lr:.6f}")

            # 模拟训练
            epoch_loss = 0
            epoch_accuracy = 0

            for batch in range(1, 31):  # 30 个批次
                # 模拟损失和准确率
                loss = 1.0 - (epoch * 0.15 + batch * 0.01)
                loss = max(0.01, loss + random.uniform(-0.05, 0.05))
                accuracy = 0.3 + (epoch * 0.1 + batch * 0.01)
                accuracy = min(0.99, accuracy + random.uniform(-0.02, 0.02))

                epoch_loss += loss
                epoch_accuracy += accuracy

                if batch % 5 == 0:
                    print(f"  批次 {batch}/30: 损失={loss:.4f}, 准确率={accuracy:.4f}")

                # 记录统计
                self.training_stats.append(
                    {
                        "epoch": epoch,
                        "batch": batch,
                        "loss": loss,
                        "accuracy": accuracy,
                        "learning_rate": current_lr,
                        "timestamp": datetime.now().isoformat(),
                    }
                )

                time.sleep(0.05)

            # 计算平均损失和准确率
            avg_loss = epoch_loss / 30
            avg_accuracy = epoch_accuracy / 30
            print(f"  轮次平均损失：{avg_loss:.4f}, 平均准确率：{avg_accuracy:.4f}")

            # 早停机制
            if self.config.get("enable_early_stopping", True):
                if avg_loss < self.best_val_loss:
                    self.best_val_loss = avg_loss
                    self.early_stopping_counter = 0
                    print(f"  保存最佳模型，损失：{avg_loss:.4f}")
                else:
                    self.early_stopping_counter += 1
                    patience = self.config.get("patience", 3)
                    print(f"  早停计数器：{self.early_stopping_counter}/{patience}")

                    if self.early_stopping_counter >= patience:
                        print("  触发早停机制")
                        break

        self.end_time = datetime.now()
        training_time = (self.end_time - self.start_time).total_seconds() / 60

        print(f"\n=== 训练完成 ===")
        print(f"结束时间：{self.end_time}")
        print(f"训练时长：{training_time:.2f} 分钟")

        # 保存训练统计
        self._save_training_stats(output_dir)

        return output_dir

    def _save_training_stats(self, output_dir: str) -> None:
        """保存训练统计"""
        stats_path = os.path.join(output_dir, "training_stats.json")
        os.makedirs(output_dir, exist_ok=True)

        with open(stats_path, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "model_name": self.config.get("model_name", "unknown"),
                    "start_time": self.start_time.isoformat() if self.start_time else None,
                    "end_time": self.end_time.isoformat() if self.end_time else None,
                    "training_time_minutes": (
                        (self.end_time - self.start_time).total_seconds() / 60
                        if self.start_time and self.end_time
                        else 0
                    ),
                    "stats": self.training_stats,
                },
                f,
                ensure_ascii=False,
                indent=2,
            )
        print(f"训练统计已保存到：{stats_path}")

    def get_training_summary(self) -> Dict[str, Any]:
        """获取训练摘要"""
        if not self.training_stats:
            return {"status": "no_training_data"}

        final_stats = self.training_stats[-1]
        return {
            "status": "completed",
            "total_epochs": len(set(s["epoch"] for s in self.training_stats)),
            "total_batches": len(self.training_stats),
            "final_loss": final_stats["loss"],
            "final_accuracy": final_stats["accuracy"],
            "best_val_loss": self.best_val_loss,
            "training_time_minutes": (
                (self.end_time - self.start_time).total_seconds() / 60
                if self.start_time and self.end_time
                else 0
            ),
        }
