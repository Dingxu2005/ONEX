"""
数据分析器

提供数据加载、统计分析和完整性检查功能。
"""

import json
import os
from typing import Dict, List, Any
from collections import Counter


class DataAnalyzer:
    """数据分析器类"""

    def __init__(self, data_path: str):
        """
        初始化数据分析器

        Args:
            data_path: 数据文件路径
        """
        self.data_path = data_path
        self.data = None
        self.stats = {}

    def load_data(self) -> Dict[str, Any]:
        """加载数据文件"""
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"数据文件不存在：{self.data_path}")
        
        with open(self.data_path, "r", encoding="utf-8") as f:
            self.data = json.load(f)
        
        return self.data

    def analyze(self) -> Dict[str, Any]:
        """执行全面的数据分析"""
        if self.data is None:
            self.load_data()
        
        self.stats = {
            "total_categories": len(self.data),
            "total_samples": 0,
            "category_stats": {},
            "difficulty_distribution": Counter(),
            "domain_distribution": Counter(),
            "missing_fields": {},
            "reasoning_length_stats": {},
        }
        
        # 统计每个类别的样本数
        for category, samples in self.data.items():
            sample_count = len(samples)
            self.stats["total_samples"] += sample_count
            self.stats["category_stats"][category] = sample_count
            
            # 统计难度分布
            for sample in samples:
                difficulty = sample.get("difficulty", "未知")
                self.stats["difficulty_distribution"][difficulty] += 1
                
                # 统计领域分布
                domain = sample.get("domain", "通用")
                self.stats["domain_distribution"][domain] += 1
                
                # 检查数据完整性
                self._check_sample_integrity(category, sample)
                
                # 统计推理步骤长度
                if "reasoning_steps" in sample:
                    length = len(sample["reasoning_steps"])
                    if "lengths" not in self.stats["reasoning_length_stats"]:
                        self.stats["reasoning_length_stats"]["lengths"] = []
                    self.stats["reasoning_length_stats"]["lengths"].append(length)
        
        # 计算推理步骤长度统计
        if "lengths" in self.stats["reasoning_length_stats"]:
            lengths = self.stats["reasoning_length_stats"]["lengths"]
            self.stats["reasoning_length_stats"]["avg"] = sum(lengths) / len(lengths)
            self.stats["reasoning_length_stats"]["max"] = max(lengths)
            self.stats["reasoning_length_stats"]["min"] = min(lengths)
        
        return self.stats

    def _check_sample_integrity(self, category: str, sample: Dict) -> None:
        """检查样本完整性"""
        required_fields = ["id", "prompt", "answer", "reasoning_steps"]
        missing = [field for field in required_fields if field not in sample]
        
        if missing:
            key = f"{category}_{sample.get('id', 'unknown')}"
            self.stats["missing_fields"][key] = missing

    def get_summary(self) -> str:
        """获取分析摘要"""
        if not self.stats:
            self.analyze()
        
        summary = []
        summary.append("=== 数据分析结果 ===")
        summary.append(f"数据文件：{self.data_path}")
        summary.append(f"数据类别数：{self.stats['total_categories']}")
        summary.append(f"总样本数：{self.stats['total_samples']}")
        summary.append("")
        
        summary.append("类别分布:")
        for category, count in self.stats["category_stats"].items():
            percentage = count / self.stats["total_samples"] * 100
            summary.append(f"  {category}: {count} ({percentage:.2f}%)")
        summary.append("")
        
        summary.append("难度级别分布:")
        for difficulty, count in self.stats["difficulty_distribution"].items():
            percentage = count / self.stats["total_samples"] * 100
            summary.append(f"  {difficulty}: {count} ({percentage:.2f}%)")
        summary.append("")
        
        summary.append("领域分布:")
        for domain, count in self.stats["domain_distribution"].items():
            percentage = count / self.stats["total_samples"] * 100
            summary.append(f"  {domain}: {count} ({percentage:.2f}%)")
        summary.append("")
        
        if self.stats["missing_fields"]:
            summary.append("发现缺失字段:")
            for sample_key, fields in list(self.stats["missing_fields"].items())[:5]:
                summary.append(f"  {sample_key}: 缺失 {fields}")
        else:
            summary.append("✓ 所有样本字段完整")
        summary.append("")
        
        if "avg" in self.stats["reasoning_length_stats"]:
            summary.append("推理步骤长度统计:")
            summary.append(f"  平均长度：{self.stats['reasoning_length_stats']['avg']:.2f}")
            summary.append(f"  最大长度：{self.stats['reasoning_length_stats']['max']}")
            summary.append(f"  最小长度：{self.stats['reasoning_length_stats']['min']}")
        
        return "\n".join(summary)

    def save_report(self, output_path: str) -> None:
        """保存分析报告到文件"""
        if not self.stats:
            self.analyze()
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(self.stats, f, ensure_ascii=False, indent=2)
