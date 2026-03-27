# ML Pipeline

机器学习训练优化框架 - 模块化重构版本

## 项目概述

ML Pipeline 是一个模块化的机器学习训练和优化框架，提供数据增强、模型训练、评估和部署功能。本项目是对原有分散脚本的重构，采用了清晰的模块化架构。

## 目录结构

```
ml_pipeline/
├── __init__.py              # 包初始化文件
├── main.py                  # 主程序入口
├── config/                  # 配置管理模块
│   ├── __init__.py
│   └── config_manager.py    # 配置管理器
├── data/                    # 数据处理模块
│   ├── __init__.py
│   ├── data_analyzer.py     # 数据分析器
│   └── data_augmenter.py    # 数据增强器
├── models/                  # 模型构建模块
│   ├── __init__.py
│   └── model_builder.py     # 模型构建器
├── training/                # 训练模块
│   ├── __init__.py
│   └── trainer.py           # 训练器
├── evaluation/              # 评估模块
│   ├── __init__.py
│   └── evaluator.py         # 评估器
└── deployment/              # 部署模块
    ├── __init__.py
    └── deployer.py          # 部署器
```

## 主要特性

### 1. 配置管理 (ConfigManager)
- 统一的配置管理和验证
- 支持从文件加载/保存配置
- 默认配置和自定义配置合并

### 2. 数据处理 (DataAnalyzer & DataAugmenter)
- **数据分析**: 加载、统计分析和完整性检查
- **数据增强**: 
  - 文本重写（同义词替换）
  - 实体替换
  - 场景转换
  - 针对高级难度样本的定向增强

### 3. 模型构建 (ModelBuilder)
- 支持多种预训练模型（GPT-2 系列、DistilGPT-2）
- 自动 GPU/CPU 检测
- 模型配置优化（dropout 等）
- 模拟模型支持（用于测试）

### 4. 训练 (Trainer)
- 动态学习率调度（余弦退火策略）
- 学习率预热
- 早停机制
- 详细的训练统计记录

### 5. 评估 (Evaluator)
- 全面的评估指标（准确率、精确率、召回率、F1 分数）
- 分难度级别评估
- 自动生成评估报告

### 6. 部署 (Deployer)
- 模型量化（8 位动态量化）
- 推理引擎优化
- 批处理策略优化
- 硬件加速适配
- 部署包生成

## 快速开始

### 安装依赖

```bash
pip install torch transformers numpy
```

### 运行演示

```bash
cd ml_pipeline
python main.py
```

### 基本使用示例

```python
from ml_pipeline.config import ConfigManager
from ml_pipeline.data import DataAnalyzer, DataAugmenter
from ml_pipeline.models import ModelBuilder
from ml_pipeline.training import Trainer
from ml_pipeline.evaluation import Evaluator
from ml_pipeline.deployment import Deployer

# 1. 配置管理
config = ConfigManager(
    model_name="gpt2",
    epochs=10,
    batch_size=8,
    learning_rate=5e-5,
    output_dir="./models/output"
)

# 2. 数据分析
analyzer = DataAnalyzer("path/to/data.json")
analyzer.analyze()
print(analyzer.get_summary())

# 3. 数据增强
augmenter = DataAugmenter(max_variants_per_sample=3)
augmented_data = augmenter.augment(original_data)

# 4. 模型构建
builder = ModelBuilder(use_cuda=True)
model, tokenizer = builder.build_model("gpt2")

# 5. 模型训练
trainer = Trainer(config.to_dict())
model_path = trainer.train(augmented_data, config.get("output_dir"))

# 6. 模型评估
evaluator = Evaluator(model_path)
results = evaluator.evaluate(eval_data)
evaluator.generate_report()

# 7. 部署优化
deployer = Deployer(model_path)
deployer.optimize()
deployer.quantize()
deployer.create_deployment_package("./deployment")
```

## 与原版本的对比

| 特性 | 原版本 | 重构后 |
|------|--------|--------|
| 代码组织 | 6 个独立脚本 | 模块化包结构 |
| 配置管理 | 硬编码 | ConfigManager 类 |
| 类型注解 | 无 | 完整的类型提示 |
| 文档字符串 | 简单 | 详细的 docstring |
| 错误处理 | 基础 | 完善的异常处理 |
| 可扩展性 | 低 | 高（模块化设计） |
| 可测试性 | 低 | 高（独立的类和方法） |

## 改进点

1. **模块化架构**: 将功能分离到独立的模块中，每个模块有明确的职责
2. **配置驱动**: 通过 ConfigManager 统一管理所有配置
3. **类型安全**: 添加完整的类型注解，提高代码可读性和可维护性
4. **文档完善**: 每个类和关键方法都有详细的文档字符串
5. **错误处理**: 添加了适当的异常处理和边界条件检查
6. **可测试性**: 独立的类设计便于单元测试
7. **可扩展性**: 易于添加新的数据增强方法、评估指标等

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
