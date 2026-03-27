# 贡献指南

欢迎参与 ONEX 项目的开发！本指南将帮助你了解如何为项目做出贡献。

## 1. 贡献方式

你可以通过以下方式为 ONEX 项目做出贡献：

- **代码贡献**：提交代码修复、新功能实现或性能优化
- **文档贡献**：改进文档、添加示例或翻译
- **问题报告**：报告 bug 或提出新功能建议
- **测试贡献**：编写测试用例或改进测试覆盖范围
- **社区支持**：回答其他用户的问题或参与讨论

## 2. 代码贡献流程

### 2.1 准备工作

1. **Fork 仓库**：在 GitHub 上 Fork ONEX 仓库到你的个人账号
2. **克隆仓库**：将 Fork 的仓库克隆到本地
   ```bash
   git clone https://github.com/YOUR_USERNAME/onex.git
   cd onex
   ```
3. **设置上游仓库**：添加原始仓库作为上游
   ```bash
   git remote add upstream https://github.com/onex-ai/onex.git
   ```
4. **创建分支**：从 `main` 分支创建新的功能分支
   ```bash
   git checkout -b feature/your-feature-name
   ```

### 2.2 开发流程

1. **编写代码**：实现功能或修复 bug
2. **运行测试**：确保所有测试通过
   ```bash
   python -m pytest
   ```
3. **代码风格**：遵循 PEP 8 编码规范
   ```bash
   black .
   isort .
   ```
4. **提交代码**：使用清晰的提交信息
   ```bash
   git add .
   git commit -m "feat: 添加新功能"  # 或 fix: 修复 bug
   ```
5. **推送分支**：将分支推送到你的 Fork
   ```bash
   git push origin feature/your-feature-name
   ```
6. **创建 Pull Request**：在 GitHub 上创建 Pull Request，描述你的更改

### 2.3 代码审核

1. **审核流程**：项目维护者会审核你的代码
2. **反馈处理**：根据审核反馈进行修改
3. **合并代码**：审核通过后，你的代码将被合并到主分支

## 3. 代码规范

### 3.1 编码风格

- **Python**：遵循 PEP 8 编码规范
  - 缩进使用 4 个空格
  - 每行最大长度 88 字符
  - 函数和类使用文档字符串
  - 使用类型注解

- **命名约定**：
  - 模块名：小写字母，单词间用下划线分隔
  - 类名：驼峰命名法（CamelCase）
  - 函数和变量名：小写字母，单词间用下划线分隔
  - 常量：全大写，单词间用下划线分隔

### 3.2 文档规范

- **函数文档**：使用 Google 风格的文档字符串
  ```python
  def function_name(param1: int, param2: str) -> bool:
      """函数描述
      
      Args:
          param1 (int): 参数 1 描述
          param2 (str): 参数 2 描述
          
      Returns:
          bool: 返回值描述
      
      Raises:
          ValueError: 异常描述
      """
  ```

- **模块文档**：每个模块顶部添加模块描述
  ```python
  """模块描述
  
  详细说明模块的功能和用途
  """
  ```

### 3.3 测试规范

- **测试覆盖**：新功能必须有对应的测试用例
- **测试命名**：测试函数以 `test_` 开头
- **测试文件**：测试文件放在 `tests` 目录下，与被测试模块结构一致

## 4. 开发工具包

### 4.1 开发环境设置

1. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```

2. **预提交钩子**：安装 pre-commit 钩子以自动检查代码风格
   ```bash
   pre-commit install
   ```

3. **开发服务器**：启动开发服务器
   ```bash
   python -m onex.services.api.server
   ```

### 4.2 常用开发命令

| 命令 | 描述 |
|------|------|
| `python -m pytest` | 运行所有测试 |
| `python -m pytest tests/test_module.py` | 运行特定模块的测试 |
| `black .` | 格式化代码 |
| `isort .` | 排序导入 |
| `flake8 .` | 检查代码风格 |
| `mypy .` | 类型检查 |
| `python -m onex.services.api.server` | 启动开发服务器 |

### 4.3 调试工具

- **日志级别**：设置 `LOG_LEVEL` 环境变量控制日志级别
  ```bash
  export LOG_LEVEL=DEBUG
  ```

- **性能分析**：使用内置的性能分析工具
  ```python
  from onex.services.inference.optimization.inference_optimization import inference_optimization
  result = inference_optimization.profile_inference(model, tokenizer, "测试文本")
  ```

## 5. 问题报告

### 5.1 报告 Bug

当你发现 Bug 时，请按照以下步骤报告：

1. **搜索现有问题**：检查是否已经有人报告了相同的问题
2. **创建新问题**：在 GitHub Issues 中创建新问题
3. **问题描述**：
   - 标题：简洁明了地描述问题
   - 环境：Python 版本、ONEX 版本、操作系统
   - 重现步骤：详细的步骤来重现问题
   - 预期行为：你期望的结果
   - 实际行为：实际发生的情况
   - 错误信息：完整的错误信息和堆栈跟踪
   - 附加信息：截图、日志等

### 5.2 提出新功能

当你有新功能建议时：

1. **搜索现有功能请求**：检查是否已经有人提出了相同的建议
2. **创建新功能请求**：在 GitHub Issues 中创建新的功能请求
3. **功能描述**：
   - 标题：简洁明了地描述功能
   - 功能说明：详细说明功能的用途和实现方案
   - 用例：功能的使用场景
   - 替代方案：如果有替代方案，请说明

## 6. 社区行为准则

我们希望 ONEX 社区是一个友好、包容的环境。请遵循以下行为准则：

- **尊重他人**：尊重所有社区成员，不论其背景、经验或观点
- **建设性反馈**：提供建设性的反馈，避免攻击性或贬低性的言论
- **包容不同观点**：接受不同的意见和解决方案
- **帮助他人**：积极帮助其他社区成员，特别是新成员
- **遵守法律法规**：遵守所有适用的法律法规

## 7. 贡献者认可

我们重视所有贡献者的工作，会在以下方面认可你的贡献：

- **贡献者列表**：在项目文档中列出所有贡献者
- **版本发布说明**：在版本发布说明中提及重要贡献
- **社区表彰**：定期在社区中表彰突出贡献者
- **贡献者徽章**：为活跃贡献者提供徽章

## 8. 商业贡献

如果你代表公司或组织贡献代码，请确保：

- 你有权贡献代码，并且代码不侵犯任何知识产权
- 代码符合项目的许可证要求
- 提供适当的联系信息，以便我们在需要时与你联系

## 9. 联系我们

如果你有任何问题或需要帮助，可以通过以下方式联系我们：

- **GitHub Issues**：https://github.com/onex-ai/onex/issues
- **Discord**：https://discord.gg/onex
- **邮件**：contributors@onex.ai

## 10. 许可证

通过贡献代码，你同意你的贡献将在 MIT 许可证下发布。详情请参阅 [LICENSE](LICENSE) 文件。

---

感谢你对 ONEX 项目的贡献！你的参与是项目成功的关键。
