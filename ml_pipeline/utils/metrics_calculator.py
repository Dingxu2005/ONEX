"""
指标计算器

提供机器学习评估指标的计算功能。
"""

from typing import Dict, List, Any, Optional
import numpy as np


class MetricsCalculator:
    """机器学习指标计算器"""

    def __init__(self):
        """初始化指标计算器"""
        self.results: Dict[str, Any] = {}

    def calculate_accuracy(
        self, y_true: List[int], y_pred: List[int]
    ) -> float:
        """
        计算准确率

        Args:
            y_true: 真实标签列表
            y_pred: 预测标签列表

        Returns:
            准确率 (0-1)
        """
        if len(y_true) != len(y_pred):
            raise ValueError("y_true 和 y_pred 长度必须相同")
        if len(y_true) == 0:
            return 0.0

        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)

    def calculate_precision_recall_f1(
        self,
        y_true: List[int],
        y_pred: List[int],
        average: str = "binary",
    ) -> Dict[str, float]:
        """
        计算精确率、召回率和 F1 分数

        Args:
            y_true: 真实标签列表
            y_pred: 预测标签列表
            average: 平均方法 ('binary', 'macro', 'micro')

        Returns:
            包含 precision, recall, f1 的字典
        """
        if len(y_true) != len(y_pred):
            raise ValueError("y_true 和 y_pred 长度必须相同")

        # 二分类情况
        if average == "binary":
            tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
            fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
            fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)

            precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
            recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
            f1 = (
                2 * (precision * recall) / (precision + recall)
                if (precision + recall) > 0
                else 0.0
            )

            return {"precision": precision, "recall": recall, "f1": f1}

        # 多分类情况
        elif average in ["macro", "micro"]:
            classes = set(y_true) | set(y_pred)
            metrics_per_class = {}

            for cls in classes:
                tp = sum(1 for t, p in zip(y_true, y_pred) if t == cls and p == cls)
                fp = sum(1 for t, p in zip(y_true, y_pred) if t != cls and p == cls)
                fn = sum(1 for t, p in zip(y_true, y_pred) if t == cls and p != cls)

                precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
                recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
                f1 = (
                    2 * (precision * recall) / (precision + recall)
                    if (precision + recall) > 0
                    else 0.0
                )

                metrics_per_class[cls] = {
                    "precision": precision,
                    "recall": recall,
                    "f1": f1,
                }

            if average == "macro":
                precision = np.mean([m["precision"] for m in metrics_per_class.values()])
                recall = np.mean([m["recall"] for m in metrics_per_class.values()])
                f1 = np.mean([m["f1"] for m in metrics_per_class.values()])
            else:  # micro
                total_tp = sum(
                    m["precision"] * (m["precision"] + m["recall"])
                    if (m["precision"] + m["recall"]) > 0
                    else 0
                    for m in metrics_per_class.values()
                )
                # 简化 micro 平均
                precision = recall = f1 = self.calculate_accuracy(y_true, y_pred)

            return {"precision": precision, "recall": recall, "f1": f1, "per_class": metrics_per_class}

        else:
            raise ValueError(f"不支持的平均方法：{average}")

    def calculate_confusion_matrix(
        self, y_true: List[int], y_pred: List[int]
    ) -> List[List[int]]:
        """
        计算混淆矩阵

        Args:
            y_true: 真实标签列表
            y_pred: 预测标签列表

        Returns:
            混淆矩阵（二维列表）
        """
        if len(y_true) != len(y_pred):
            raise ValueError("y_true 和 y_pred 长度必须相同")

        classes = sorted(set(y_true) | set(y_pred))
        class_to_idx = {cls: idx for idx, cls in enumerate(classes)}
        n_classes = len(classes)

        matrix = [[0] * n_classes for _ in range(n_classes)]

        for t, p in zip(y_true, y_pred):
            matrix[class_to_idx[t]][class_to_idx[p]] += 1

        return matrix

    def calculate_all_metrics(
        self,
        y_true: List[int],
        y_pred: List[int],
        labels: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """
        计算所有评估指标

        Args:
            y_true: 真实标签列表
            y_pred: 预测标签列表
            labels: 标签名称列表（可选）

        Returns:
            包含所有指标的字典
        """
        accuracy = self.calculate_accuracy(y_true, y_pred)
        prf = self.calculate_precision_recall_f1(y_true, y_pred)
        confusion = self.calculate_confusion_matrix(y_true, y_pred)

        results = {
            "accuracy": accuracy,
            "precision": prf["precision"],
            "recall": prf["recall"],
            "f1_score": prf["f1"],
            "confusion_matrix": confusion,
            "total_samples": len(y_true),
        }

        if labels:
            results["labels"] = labels

        self.results = results
        return results

    def print_report(self, labels: Optional[List[str]] = None) -> None:
        """
        打印评估报告

        Args:
            labels: 标签名称列表（可选）
        """
        if not self.results:
            print("请先计算指标")
            return

        print("\n=== 评估报告 ===")
        print(f"准确率：{self.results['accuracy']:.4f}")
        print(f"精确率：{self.results['precision']:.4f}")
        print(f"召回率：{self.results['recall']:.4f}")
        print(f"F1 分数：{self.results['f1_score']:.4f}")
        print(f"总样本数：{self.results['total_samples']}")

        if "per_class" in self.results.get("precision", {}):
            print("\n各类别指标:")
            for cls, metrics in self.results.get("per_class", {}).items():
                print(f"  类别 {cls}:")
                print(f"    精确率：{metrics['precision']:.4f}")
                print(f"    召回率：{metrics['recall']:.4f}")
                print(f"    F1 分数：{metrics['f1']:.4f}")

        print("\n混淆矩阵:")
        for row in self.results["confusion_matrix"]:
            print("  ", row)
