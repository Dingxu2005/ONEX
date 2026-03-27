#!/usr/bin/env python3
"""
ML Pipeline 主程序

演示如何使用重构后的模块化 ML Pipeline 框架。
"""

import json
import os
from ml_pipeline.config import ConfigManager
from ml_pipeline.data import DataAnalyzer, DataAugmenter
from ml_pipeline.models import ModelBuilder
from ml_pipeline.training import Trainer
from ml_pipeline.evaluation import Evaluator
from ml_pipeline.deployment import Deployer


def create_sample_data() -> dict:
    """创建示例数据用于演示"""
    return {
        "logical_reasoning": [
            {
                "id": "sample_001",
                "prompt": "如果今天下雨，那么我会带伞。今天下雨了。所以，会发生什么？",
                "answer": "我会带伞",
                "difficulty": "初级",
                "domain": "日常逻辑",
                "reasoning_steps": ["识别前提条件", "应用逻辑规则", "得出结论"],
            },
            {
                "id": "sample_002",
                "prompt": "所有的哺乳动物都是温血动物。狗是哺乳动物。所以，狗是什么？",
                "answer": "狗是温血动物",
                "difficulty": "中级",
                "domain": "分类推理",
                "reasoning_steps": ["理解全称命题", "识别类别关系", "推导结论"],
            },
            {
                "id": "sample_003",
                "prompt": "如果所有学生都学习，并且有些学生学习努力，那么可以得出什么结论？",
                "answer": "有些学生学习努力且所有学生都学习",
                "difficulty": "高级",
                "domain": "谓词逻辑",
                "reasoning_steps": [
                    "分析全称量词",
                    "分析存在量词",
                    "综合两个命题",
                    "得出逻辑结论",
                ],
            },
        ],
        "mathematical_reasoning": [
            {
                "id": "sample_004",
                "prompt": "如果 2+2=4，那么 2+2+2 等于多少？",
                "answer": "6",
                "difficulty": "初级",
                "domain": "基础数学",
                "reasoning_steps": ["理解加法运算", "逐步计算"],
            },
        ],
    }


def main():
    """主函数：演示完整的 ML Pipeline 流程"""
    print("=" * 60)
    print("ML Pipeline - 机器学习训练优化框架演示")
    print("=" * 60)

    # 1. 配置管理
    print("\n[1/6] 配置管理")
    config = ConfigManager(
        model_name="gpt2",
        epochs=5,
        batch_size=8,
        learning_rate=5e-5,
        output_dir="./models/demo_output",
    )
    print(f"配置已初始化：{config.to_dict()}")

    # 2. 数据分析
    print("\n[2/6] 数据分析")
    sample_data = create_sample_data()
    
    # 保存示例数据到临时文件
    temp_data_path = "./temp_sample_data.json"
    with open(temp_data_path, "w", encoding="utf-8") as f:
        json.dump(sample_data, f, ensure_ascii=False, indent=2)
    
    analyzer = DataAnalyzer(temp_data_path)
    analyzer.analyze()
    print(analyzer.get_summary())

    # 3. 数据增强
    print("\n[3/6] 数据增强")
    augmenter = DataAugmenter(max_variants_per_sample=2)
    augmented_data = augmenter.augment(sample_data, output_path="./augmented_data.json")
    augmenter.print_stats()

    # 4. 模型构建
    print("\n[4/6] 模型构建")
    builder = ModelBuilder(use_cuda=False)
    model_config = builder.get_model_config(config.get("model_name"))
    print(f"模型配置：{model_config}")
    
    # 构建模型（使用模拟模式，避免下载大模型）
    model, tokenizer = builder.build_model(
        config.get("model_name"),
        dropout=config.get("dropout", 0.1),
        attention_dropout=config.get("attention_dropout", 0.1),
        use_mock=True,  # 使用模拟模型进行演示
    )
    print(f"模型信息：{builder.get_model_info()}")

    # 5. 模型训练
    print("\n[5/6] 模型训练")
    trainer = Trainer(config.to_dict())
    model_path = trainer.train(
        train_data=augmented_data,
        output_dir=config.get("output_dir"),
        epochs=3,  # 演示用较少轮数
    )

    # 6. 模型评估
    print("\n[6/6] 模型评估与部署")
    evaluator = Evaluator(model_path)
    
    # 准备评估数据（使用原始数据模拟）
    eval_data = {
        category: {"val": samples} for category, samples in sample_data.items()
    }
    
    evaluator.evaluate(eval_data, output_dir=model_path)
    evaluator.generate_report(os.path.join(model_path, "evaluation_report.md"))

    # 部署优化
    deployer = Deployer(model_path)
    deployer.optimize()
    deployer.quantize()
    deployer.create_deployment_package(os.path.join(model_path, "deployment_package"))

    # 清理临时文件
    if os.path.exists(temp_data_path):
        os.remove(temp_data_path)

    print("\n" + "=" * 60)
    print("ML Pipeline 演示完成！")
    print(f"模型输出目录：{model_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()
