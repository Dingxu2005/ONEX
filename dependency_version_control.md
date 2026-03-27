# ONEX 框架依赖管理策略与版本控制方案

## 1. 依赖管理策略

### 1.1 依赖分类

- **核心依赖**：框架必需的依赖，如 FastAPI、PyTorch 等
- **可选依赖**：特定功能的依赖，如某些领域适配器的依赖
- **开发依赖**：开发和测试的依赖，如 pytest、flake8 等
- **生产依赖**：生产环境的依赖，不包括开发工具

### 1.2 依赖文件

#### 1.2.1 requirements.txt

- **用途**：主要依赖文件，包含所有核心和生产依赖
- **格式**：
  ```
  # 核心依赖
  fastapi==0.104.1
  uvicorn==0.24.0
  pytorch==2.0.1
  transformers==4.35.2
  
  # 数据处理
  pandas==2.0.3
  numpy==1.24.4
  
  # 监控
  prometheus-client==0.17.1
  
  # 安全
  pyjwt==2.8.0
  cryptography==41.0.5
  ```

#### 1.2.2 requirements-dev.txt

- **用途**：开发依赖文件，包含开发和测试所需的依赖
- **格式**：
  ```
  # 测试
  pytest==7.4.3
  pytest-cov==4.1.0
  
  # 代码质量
  flake8==6.1.0
  black==23.11.0
  isort==5.12.0
  mypy==1.7.1
  
  # 安全
  bandit==1.7.5
  safety==2.3.5
  ```

#### 1.2.3 setup.py

- **用途**：包安装配置，定义包的元数据和依赖
- **格式**：
  ```python
  from setuptools import setup, find_packages

  setup(
      name="onex",
      version="1.0.0",
      description="ONEX AI Framework",
      author="ONEX Team",
      author_email="contact@onex.com",
      packages=find_packages(),
      install_requires=[
          "fastapi>=0.104.0",
          "uvicorn>=0.24.0",
          "pytorch>=2.0.0",
          "transformers>=4.35.0",
          "pandas>=2.0.0",
          "numpy>=1.24.0",
          "prometheus-client>=0.17.0",
          "pyjwt>=2.8.0",
          "cryptography>=41.0.0"
      ],
      extras_require={
          "dev": [
              "pytest>=7.4.0",
              "pytest-cov>=4.1.0",
              "flake8>=6.1.0",
              "black>=23.11.0",
              "isort>=5.12.0",
              "mypy>=1.7.0",
              "bandit>=1.7.0",
              "safety>=2.3.0"
          ]
      },
      classifiers=[
          "Programming Language :: Python :: 3.9",
          "License :: OSI Approved :: MIT License",
          "Operating System :: OS Independent",
      ],
      python_requires=">=3.9",
  )
  ```

### 1.3 版本管理

#### 1.3.1 版本规范

- **核心依赖**：使用固定版本，确保系统稳定性
  - 示例：`fastapi==0.104.1`
- **非核心依赖**：使用版本范围，允许小版本更新
  - 示例：`pandas>=2.0.0,<3.0.0`
- **开发依赖**：使用最新版本，获取最新功能和修复
  - 示例：`pytest>=7.4.0`

#### 1.3.2 依赖锁定

- **使用 pip-compile**：从 requirements.in 生成锁定的 requirements.txt
- **使用 Pipenv**：使用 Pipfile.lock 锁定依赖
- **使用 Poetry**：使用 poetry.lock 锁定依赖

#### 1.3.3 依赖解析

- **依赖冲突**：使用 `pip check` 检查依赖冲突
- **依赖树**：使用 `pip show -f package` 查看依赖树
- **依赖更新**：定期更新依赖，解决安全漏洞和获取新功能

### 1.4 依赖安装

#### 1.4.1 环境隔离

- **使用虚拟环境**：
  - `venv`：Python 内置的虚拟环境
  - `conda`：Anaconda 虚拟环境
  - `pyenv`：多版本 Python 管理

#### 1.4.2 安装命令

- **安装核心依赖**：
  ```bash
  pip install -r requirements.txt
  ```
- **安装开发依赖**：
  ```bash
  pip install -r requirements-dev.txt
  ```
- **安装包**：
  ```bash
  pip install -e .
  ```

#### 1.4.3 依赖缓存

- **使用 pip 缓存**：`pip install --cache-dir /path/to/cache`
- **使用 Docker 缓存**：在 Dockerfile 中使用多阶段构建
- **使用 CI/CD 缓存**：在 CI/CD 配置中缓存依赖

### 1.5 依赖安全

- **安全检查**：使用 `safety check` 检查依赖安全漏洞
- **定期更新**：定期更新依赖，修复安全漏洞
- **依赖审计**：定期审计依赖，移除不必要的依赖

## 2. 版本控制方案

### 2.1 版本号规范

- **版本号格式**：`MAJOR.MINOR.PATCH`
- **MAJOR**：不兼容的 API 变更
- **MINOR**：向下兼容的功能添加
- **PATCH**：向下兼容的 bug 修复
- **预发布版本**：`MAJOR.MINOR.PATCH-alpha.1`, `MAJOR.MINOR.PATCH-beta.1`, `MAJOR.MINOR.PATCH-rc.1`

### 2.2 分支管理

#### 2.2.1 分支策略

- **main**：稳定版本分支，只接受从 release 分支的合并
- **develop**：开发分支，集成所有功能和 bug 修复
- **feature/**：功能分支，从 develop 分支创建，完成后合并回 develop
- **bugfix/**：bug 修复分支，从 develop 分支创建，完成后合并回 develop 和 main
- **release/**：发布分支，从 develop 分支创建，进行发布前的准备工作
- **hotfix/**：热修复分支，从 main 分支创建，用于修复生产环境的紧急问题

#### 2.2.2 分支命名

- **功能分支**：`feature/feature-name`
- **bug 修复分支**：`bugfix/bug-description`
- **发布分支**：`release/v1.0.0`
- **热修复分支**：`hotfix/hotfix-description`

### 2.3 提交规范

#### 2.3.1 提交信息格式

- **格式**：`type(scope): subject`
- **type**：
  - `feat`：新功能
  - `fix`：bug 修复
  - `docs`：文档更新
  - `style`：代码风格修改
  - `refactor`：代码重构
  - `test`：测试相关
  - `chore`：构建、依赖等其他修改
- **scope**：可选，提交的范围
- **subject**：简短的提交描述，不超过 50 字符
- **body**：可选，详细的提交描述
- **footer**：可选，包含 breaking changes 和 issue 引用

#### 2.3.2 提交示例

```
feat(nlp): add text generation endpoint

Add a new endpoint for text generation using GPT-2 model.

Breaking changes:
- None

Closes #123
```

### 2.4 发布流程

1. **创建发布分支**：从 develop 分支创建 release 分支
   ```bash
   git checkout -b release/v1.0.0 develop
   ```

2. **更新版本号**：更新代码中的版本号
   - `setup.py`
   - `__init__.py`
   - 其他版本相关文件

3. **运行测试**：确保所有测试通过
   ```bash
   pytest
   ```

4. **构建包**：构建发布包
   ```bash
   python setup.py sdist bdist_wheel
   ```

5. **合并到 main**：将 release 分支合并到 main 分支
   ```bash
   git checkout main
   git merge release/v1.0.0
   ```

6. **打标签**：为发布创建标签
   ```bash
   git tag -a v1.0.0 -m "Release v1.0.0"
   ```

7. **推送标签**：将标签推送到远程仓库
   ```bash
   git push origin v1.0.0
   ```

8. **合并回 develop**：将 release 分支合并回 develop 分支
   ```bash
   git checkout develop
   git merge release/v1.0.0
   ```

9. **删除发布分支**：删除临时的 release 分支
   ```bash
   git branch -d release/v1.0.0
   ```

### 2.5 版本发布

- **发布渠道**：
  - PyPI：Python 包索引
  - GitHub Releases：发布说明和资产
  - Docker Hub：容器镜像

- **发布说明**：
  - 包含新功能
  - 包含 bug 修复
  - 包含 breaking changes
  - 包含升级指南

### 2.6 版本回滚

- **回滚策略**：
  1. 从 main 分支创建回滚分支
  2. 重置到之前的稳定版本
  3. 测试回滚版本
  4. 合并回 main 分支
  5. 重新发布

- **回滚命令**：
  ```bash
  git checkout -b rollback/v0.9.0 main
  git reset --hard v0.9.0
  git checkout main
  git merge rollback/v0.9.0
  git tag -a v0.9.1 -m "Rollback to v0.9.0"
  git push origin v0.9.1
  ```

## 3. 依赖管理与版本控制的关系

### 3.1 依赖版本与项目版本

- **核心依赖**：与项目版本同步更新
- **可选依赖**：根据功能需求更新
- **开发依赖**：根据工具版本更新

### 3.2 版本控制对依赖的影响

- **分支**：不同分支可能使用不同版本的依赖
- **标签**：每个标签对应特定版本的依赖
- **发布**：发布版本包含锁定的依赖版本

### 3.3 依赖管理对版本控制的影响

- **依赖文件**：依赖文件应纳入版本控制
- **依赖锁定**：依赖锁定文件应纳入版本控制
- **环境配置**：环境配置文件应纳入版本控制

## 4. 最佳实践

### 4.1 依赖管理最佳实践

- **定期更新依赖**：每月更新一次依赖
- **使用依赖锁定**：确保环境一致性
- **检查依赖安全**：定期检查依赖安全漏洞
- **最小化依赖**：只包含必要的依赖
- **文档化依赖**：记录依赖的用途和版本

### 4.2 版本控制最佳实践

- **遵循分支策略**：严格按照分支策略进行开发
- **规范提交信息**：使用语义化提交信息
- **定期合并**：定期将 develop 分支合并到 main 分支
- **标签管理**：为每个发布创建标签
- **发布管理**：规范发布流程和发布说明

### 4.3 持续集成/持续部署

- **CI/CD 配置**：
  - 代码风格检查
  - 类型检查
  - 测试
  - 安全检查
  - 构建
  - 部署

- **自动化**：
  - 自动测试
  - 自动构建
  - 自动部署
  - 自动发布

## 5. 总结

ONEX 框架的依赖管理策略和版本控制方案设计旨在确保项目的稳定性、可维护性和可重复性。通过合理的依赖管理和版本控制，可以提高开发效率，减少错误，确保系统的可靠性。

依赖管理策略确保了项目依赖的一致性和安全性，而版本控制方案确保了代码的可追溯性和可管理性。两者相辅相成，共同构成了 ONEX 框架的基础保障。

随着项目的发展和技术的进步，ONEX 框架的依赖管理策略和版本控制方案也将不断演进和优化，以适应新的业务需求和技术发展。