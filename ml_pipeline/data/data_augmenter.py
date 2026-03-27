"""
数据增强器

提供系统性的数据增强功能，包括文本重写、实体替换和场景转换。
"""

import json
import os
from typing import Dict, List, Any


class DataAugmenter:
    """数据增强器类"""

    # 同义词映射
    SYNONYMS = {
        "如果": ["假如", "假设", "要是", "倘若"],
        "所有的": ["全部", "每一个", "一切", "凡是"],
        "那么": ["就", "则", "因此"],
        "所以": ["因此", "因而", "故而"],
        "会": ["将会", "将"],
    }

    # 实体替换映射
    ENTITY_MAPPINGS = {
        "下雨": ["下雪", "刮风", "打雷"],
        "带伞": ["带雨衣", "带帽子", "带外套"],
        "哺乳动物": ["鸟类", "爬行动物", "鱼类"],
        "温血动物": ["冷血动物", "恒温动物", "变温动物"],
        "狗": ["猫", "牛", "羊"],
        "学生": ["员工", "工人", "教师"],
        "学习": ["工作", "劳动", "教学"],
    }

    # 场景转换规则
    SCENE_TRANSFORMS = [
        ("如果今天下雨", "如果明天下雪"),
        ("所有的哺乳动物", "所有的鸟类"),
        ("努力学习", "认真工作"),
        ("考试及格", "任务完成"),
    ]

    def __init__(self, max_variants_per_sample: int = 3):
        """
        初始化数据增强器

        Args:
            max_variants_per_sample: 每个样本最多生成的变体数量
        """
        self.max_variants = max_variants_per_sample
        self.stats = {
            "total_original": 0,
            "total_augmented": 0,
            "high_difficulty_count": 0,
            "by_category": {},
        }

    def augment(self, data: Dict[str, List[Dict]], output_path: str = None) -> Dict[str, List[Dict]]:
        """
        执行数据增强

        Args:
            data: 原始数据字典
            output_path: 输出文件路径（可选）

        Returns:
            增强后的数据
        """
        augmented_data = {}
        
        for category, samples in data.items():
            augmented_samples = []
            category_stats = {"original": 0, "augmented": 0}
            
            for sample in samples:
                self.stats["total_original"] += 1
                category_stats["original"] += 1
                augmented_samples.append(sample)
                
                # 针对高级难度样本进行增强
                if sample.get("difficulty") == "高级":
                    self.stats["high_difficulty_count"] += 1
                    variants = self._generate_variants(sample)
                    augmented_samples.extend(variants)
                    category_stats["augmented"] += len(variants)
            
            augmented_data[category] = augmented_samples
            self.stats["total_augmented"] += len(augmented_samples)
            self.stats["by_category"][category] = category_stats
        
        # 保存增强后的数据
        if output_path:
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(augmented_data, f, ensure_ascii=False, indent=2)
        
        return augmented_data

    def _generate_variants(self, sample: Dict) -> List[Dict]:
        """生成样本变体"""
        variants = []
        
        # 1. 文本重写变体
        variants.extend(self._rewrite_text(sample))
        
        # 2. 实体替换变体
        variants.extend(self._replace_entities(sample))
        
        # 3. 场景转换变体
        variants.extend(self._transform_scene(sample))
        
        # 限制变体数量
        return variants[:self.max_variants]

    def _rewrite_text(self, sample: Dict) -> List[Dict]:
        """文本重写"""
        variants = []
        prompt = sample["prompt"]
        
        for key, syns in self.SYNONYMS.items():
            if key in prompt:
                for syn in syns:
                    if syn != key:
                        new_prompt = prompt.replace(key, syn)
                        new_sample = self._create_variant(sample, new_prompt, "rewrite")
                        variants.append(new_sample)
        
        return variants

    def _replace_entities(self, sample: Dict) -> List[Dict]:
        """实体替换"""
        variants = []
        prompt = sample["prompt"]
        answer = sample.get("answer", "")
        
        for entity, replacements in self.ENTITY_MAPPINGS.items():
            if entity in prompt:
                for replacement in replacements:
                    new_prompt = prompt.replace(entity, replacement)
                    new_answer = answer.replace(entity, replacement)
                    new_sample = self._create_variant(
                        sample, new_prompt, "entity", answer_override=new_answer
                    )
                    variants.append(new_sample)
        
        return variants

    def _transform_scene(self, sample: Dict) -> List[Dict]:
        """场景转换"""
        variants = []
        prompt = sample["prompt"]
        
        for old_scene, new_scene in self.SCENE_TRANSFORMS:
            if old_scene in prompt:
                new_prompt = prompt.replace(old_scene, new_scene)
                new_sample = self._create_variant(sample, new_prompt, "scene")
                variants.append(new_sample)
        
        return variants

    def _create_variant(
        self,
        sample: Dict,
        new_prompt: str,
        variant_type: str,
        answer_override: str = None,
    ) -> Dict:
        """创建变体样本"""
        new_sample = sample.copy()
        new_sample["id"] = f"{sample['id']}_{variant_type}_{hash(new_prompt) % 10000}"
        new_sample["prompt"] = new_prompt
        new_sample["is_augmented"] = True
        new_sample["augmentation_type"] = variant_type
        
        if answer_override:
            new_sample["answer"] = answer_override
        
        return new_sample

    def get_stats(self) -> Dict[str, Any]:
        """获取增强统计信息"""
        return self.stats.copy()

    def print_stats(self) -> None:
        """打印增强统计信息"""
        print("=== 数据增强统计 ===")
        print(f"原始样本数：{self.stats['total_original']}")
        print(f"增强后样本数：{self.stats['total_augmented']}")
        print(f"高级难度样本数：{self.stats['high_difficulty_count']}")
        print("")
        print("各类别增强情况:")
        for category, stats in self.stats["by_category"].items():
            print(f"  {category}: 原始={stats['original']}, 增强={stats['augmented']}")
