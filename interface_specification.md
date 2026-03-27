# ONEX 框架接口规范文档

## 1. 接口概述

ONEX 框架的接口设计遵循 RESTful API 规范，采用分层设计，从核心层到接口层逐级暴露功能。本文档详细定义了各个模块的接口规范、参数、返回值和交互逻辑。

## 2. 核心层接口

### 2.1 配置管理接口

#### 2.1.1 ConfigManager 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `load_config()` | 无 | `Config` 对象 | 加载配置 |
| `get_config()` | `key: str` | 任意类型 | 获取配置值 |
| `set_config()` | `key: str, value: Any` | 无 | 设置配置值 |
| `get_env()` | 无 | `str` | 获取当前环境 |
| `is_development()` | 无 | `bool` | 是否为开发环境 |
| `is_production()` | 无 | `bool` | 是否为生产环境 |
| `is_testing()` | 无 | `bool` | 是否为测试环境 |

### 2.2 日志系统接口

#### 2.2.1 LoggerFactory 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `get_logger()` | `name: str` | `Logger` 对象 | 获取日志实例 |
| `set_level()` | `level: int` | 无 | 设置日志级别 |
| `add_handler()` | `handler: Handler` | 无 | 添加日志处理器 |
| `remove_handler()` | `handler: Handler` | 无 | 移除日志处理器 |

### 2.3 安全模块接口

#### 2.3.1 SecurityManager 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `generate_token()` | `user_id: str, expires_delta: timedelta` | `str` | 生成 JWT token |
| `verify_token()` | `token: str` | `dict` | 验证 JWT token |
| `hash_password()` | `password: str` | `str` | 密码哈希 |
| `verify_password()` | `plain_password: str, hashed_password: str` | `bool` | 验证密码 |
| `encrypt()` | `data: str, key: str` | `str` | 加密数据 |
| `decrypt()` | `data: str, key: str` | `str` | 解密数据 |

### 2.4 工具函数接口

#### 2.4.1 数据处理工具

| 函数 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `load_json()` | `file_path: str` | `dict` | 加载 JSON 文件 |
| `save_json()` | `data: dict, file_path: str` | 无 | 保存 JSON 文件 |
| `load_csv()` | `file_path: str` | `DataFrame` | 加载 CSV 文件 |
| `save_csv()` | `data: DataFrame, file_path: str` | 无 | 保存 CSV 文件 |
| `normalize_data()` | `data: np.ndarray` | `np.ndarray` | 数据归一化 |
| `denormalize_data()` | `data: np.ndarray, mean: float, std: float` | `np.ndarray` | 数据反归一化 |

#### 2.4.2 文件操作工具

| 函数 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `create_directory()` | `path: str` | 无 | 创建目录 |
| `delete_directory()` | `path: str` | 无 | 删除目录 |
| `copy_file()` | `src: str, dest: str` | 无 | 复制文件 |
| `move_file()` | `src: str, dest: str` | 无 | 移动文件 |
| `delete_file()` | `path: str` | 无 | 删除文件 |
| `file_exists()` | `path: str` | `bool` | 文件是否存在 |
| `list_files()` | `directory: str, pattern: str` | `List[str]` | 列出文件 |

## 3. 服务层接口

### 3.1 NLP服务接口

#### 3.1.1 ModelLoader 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `load_model()` | `model_name: str, **kwargs` | `Model` 对象 | 加载模型 |
| `unload_model()` | `model_name: str` | 无 | 卸载模型 |
| `get_model()` | `model_name: str` | `Model` 对象 | 获取模型 |
| `list_models()` | 无 | `List[str]` | 列出可用模型 |

#### 3.1.2 TextGenerator 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `generate()` | `prompt: str, max_length: int = 100, temperature: float = 0.7` | `str` | 生成文本 |
| `generate_batch()` | `prompts: List[str], max_length: int = 100, temperature: float = 0.7` | `List[str]` | 批量生成文本 |
| `set_model()` | `model: Model` | 无 | 设置模型 |
| `get_model()` | 无 | `Model` 对象 | 获取模型 |

#### 3.1.3 SentimentAnalyzer 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `analyze()` | `text: str` | `dict` | 情感分析 |
| `analyze_batch()` | `texts: List[str]` | `List[dict]` | 批量情感分析 |
| `set_model()` | `model: Model` | 无 | 设置模型 |
| `get_model()` | 无 | `Model` 对象 | 获取模型 |

### 3.2 多模态服务接口

#### 3.2.1 MultimodalModelLoader 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `load_model()` | `model_name: str, **kwargs` | `Model` 对象 | 加载多模态模型 |
| `unload_model()` | `model_name: str` | 无 | 卸载多模态模型 |
| `get_model()` | `model_name: str` | `Model` 对象 | 获取多模态模型 |
| `list_models()` | 无 | `List[str]` | 列出可用多模态模型 |

#### 3.2.2 ImageProcessor 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `process()` | `image_path: str` | `np.ndarray` | 处理图像 |
| `process_batch()` | `image_paths: List[str]` | `List[np.ndarray]` | 批量处理图像 |
| `resize()` | `image: np.ndarray, size: Tuple[int, int]` | `np.ndarray` | 调整图像大小 |
| `normalize()` | `image: np.ndarray` | `np.ndarray` | 图像归一化 |

#### 3.2.3 ImageCaptioner 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `caption()` | `image_path: str` | `str` | 生成图像描述 |
| `caption_batch()` | `image_paths: List[str]` | `List[str]` | 批量生成图像描述 |
| `set_model()` | `model: Model` | 无 | 设置模型 |
| `get_model()` | 无 | `Model` 对象 | 获取模型 |

### 3.3 推理服务接口

#### 3.3.1 InferenceEngine 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `infer()` | `input_data: Any, **kwargs` | `Any` | 执行推理 |
| `infer_batch()` | `input_data_list: List[Any], **kwargs` | `List[Any]` | 批量执行推理 |
| `set_model()` | `model: Model` | 无 | 设置模型 |
| `get_model()` | 无 | `Model` 对象 | 获取模型 |
| `warmup()` | 无 | 无 | 模型预热 |
| `get_stats()` | 无 | `dict` | 获取推理统计信息 |

#### 3.3.2 ModelOptimizer 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `optimize()` | `model: Model, optimization_level: str = "medium"` | `Model` 对象 | 优化模型 |
| `quantize()` | `model: Model, precision: str = "int8"` | `Model` 对象 | 模型量化 |
| `prune()` | `model: Model, pruning_rate: float = 0.5` | `Model` 对象 | 模型剪枝 |
| `export_onnx()` | `model: Model, output_path: str` | 无 | 导出为 ONNX 格式 |
| `get_optimization_metrics()` | `original_model: Model, optimized_model: Model` | `dict` | 获取优化指标 |

### 3.4 学习服务接口

#### 3.4.1 AutoLearningEngine 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `start()` | 无 | 无 | 启动自动学习引擎 |
| `stop()` | 无 | 无 | 停止自动学习引擎 |
| `train()` | `data: Any, **kwargs` | `Model` 对象 | 训练模型 |
| `update()` | `model: Model, data: Any` | `Model` 对象 | 更新模型 |
| `evaluate()` | `model: Model, data: Any` | `dict` | 评估模型 |
| `get_training_status()` | 无 | `dict` | 获取训练状态 |

#### 3.4.2 ModelUpdater 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `update_model()` | `model: Model, new_data: Any` | `Model` 对象 | 更新模型 |
| `backup_model()` | `model: Model, path: str` | 无 | 备份模型 |
| `restore_model()` | `path: str` | `Model` 对象 | 恢复模型 |
| `get_model_version()` | `model: Model` | `str` | 获取模型版本 |
| `set_model_version()` | `model: Model, version: str` | 无 | 设置模型版本 |

### 3.5 领域服务接口

#### 3.5.1 AdapterManager 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `register_adapter()` | `name: str, adapter_class: Type[BaseAdapter]` | 无 | 注册适配器 |
| `unregister_adapter()` | `name: str` | 无 | 注销适配器 |
| `get_adapter()` | `name: str` | `BaseAdapter` 对象 | 获取适配器 |
| `list_adapters()` | 无 | `List[str]` | 列出可用适配器 |

#### 3.5.2 BaseAdapter 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `process()` | `data: Any` | `Any` | 处理数据 |
| `validate()` | `data: Any` | `bool` | 验证数据 |
| `get_config()` | 无 | `dict` | 获取适配器配置 |
| `set_config()` | `config: dict` | 无 | 设置适配器配置 |

### 3.6 监控服务接口

#### 3.6.1 MetricsCollector 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `record_api_request()` | `endpoint: str, method: str, status_code: int, latency: float` | 无 | 记录 API 请求 |
| `record_inference()` | `model_name: str, latency: float, input_size: int, output_size: int` | 无 | 记录推理 |
| `record_training()` | `model_name: str, epoch: int, loss: float, accuracy: float` | 无 | 记录训练 |
| `start_metrics_server()` | `port: int = 8001` | 无 | 启动指标服务器 |
| `stop_metrics_server()` | 无 | 无 | 停止指标服务器 |
| `start_system_metrics_collection()` | 无 | 无 | 启动系统指标收集 |
| `stop_system_metrics_collection()` | 无 | 无 | 停止系统指标收集 |
| `get_metrics()` | `metric_name: str` | `float` | 获取指标值 |

#### 3.6.2 MetricsAnalyzer 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `analyze_metrics()` | `metrics: dict, time_range: str = "1h"` | `dict` | 分析指标 |
| `detect_anomalies()` | `metrics: dict, threshold: float = 0.1` | `List[dict]` | 检测异常 |
| `generate_report()` | `metrics: dict, time_range: str = "1d"` | `dict` | 生成报告 |
| `get_trend()` | `metric_name: str, time_range: str = "1d"` | `List[dict]` | 获取指标趋势 |

### 3.7 反馈服务接口

#### 3.7.1 UserFeedbackCollector 类

| 方法 | 参数 | 返回值 | 描述 |
|------|------|--------|------|
| `collect_feedback()` | `user_id: str, feedback: str, rating: int, context: dict` | `str` | 收集反馈 |
| `get_feedback()` | `feedback_id: str` | `dict` | 获取反馈 |
| `get_feedback_statistics()` | `time_range: str = "1d"` | `dict` | 获取反馈统计 |
| `get_top_issues()` | `limit: int = 10` | `List[dict]` | 获取 top 问题 |
| `export_feedback()` | `format: str = "json", start_date: str, end_date: str` | `str` | 导出反馈 |

## 4. 接口层 API

### 4.1 NLP API

#### 4.1.1 文本生成

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/nlp/generate` | `POST` | `{"prompt": str, "max_length": int, "temperature": float}` | `{"generated_text": str, "time_taken": float}` | 生成文本 |
| `/nlp/generate/batch` | `POST` | `{"prompts": List[str], "max_length": int, "temperature": float}` | `{"generated_texts": List[str], "time_taken": float}` | 批量生成文本 |

#### 4.1.2 情感分析

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/nlp/sentiment` | `POST` | `{"text": str}` | `{"sentiment": str, "score": float, "time_taken": float}` | 情感分析 |
| `/nlp/sentiment/batch` | `POST` | `{"texts": List[str]}` | `{"results": List[{"sentiment": str, "score": float}], "time_taken": float}` | 批量情感分析 |

#### 4.1.3 命名实体识别

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/nlp/ner` | `POST` | `{"text": str}` | `{"entities": List[{"text": str, "label": str, "start": int, "end": int}], "time_taken": float}` | 命名实体识别 |
| `/nlp/ner/batch` | `POST` | `{"texts": List[str]}` | `{"results": List[{"entities": List[{"text": str, "label": str, "start": int, "end": int}]}], "time_taken": float}` | 批量命名实体识别 |

### 4.2 多模态 API

#### 4.2.1 图像描述

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/multimodal/image-caption` | `POST` | `{"image_url": str}` | `{"caption": str, "time_taken": float}` | 生成图像描述 |
| `/multimodal/image-caption/batch` | `POST` | `{"image_urls": List[str]}` | `{"captions": List[str], "time_taken": float}` | 批量生成图像描述 |

#### 4.2.2 多模态生成

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/multimodal/generate` | `POST` | `{"prompt": str, "image_url": str, "max_length": int}` | `{"generated_text": str, "time_taken": float}` | 多模态生成 |

### 4.3 推理 API

#### 4.3.1 模型推理

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/inference/predict` | `POST` | `{"model_name": str, "input": Any}` | `{"output": Any, "time_taken": float}` | 模型推理 |
| `/inference/predict/batch` | `POST` | `{"model_name": str, "inputs": List[Any]}` | `{"outputs": List[Any], "time_taken": float}` | 批量模型推理 |

#### 4.3.2 模型管理

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/inference/models` | `GET` | 无 | `{"models": List[str]}` | 列出模型 |
| `/inference/models/{model_name}` | `GET` | 无 | `{"model_info": dict}` | 获取模型信息 |
| `/inference/models/{model_name}` | `DELETE` | 无 | `{"status": "success"}` | 删除模型 |

### 4.4 学习 API

#### 4.4.1 模型训练

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/learning/train` | `POST` | `{"model_name": str, "training_data": Any, "hyperparameters": dict}` | `{"training_id": str, "status": "started"}` | 开始训练 |
| `/learning/train/{training_id}` | `GET` | 无 | `{"status": str, "progress": float, "metrics": dict}` | 获取训练状态 |
| `/learning/train/{training_id}` | `POST` | `{"action": "stop"}` | `{"status": "stopped"}` | 停止训练 |

#### 4.4.2 模型更新

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/learning/update` | `POST` | `{"model_name": str, "update_data": Any}` | `{"update_id": str, "status": "started"}` | 开始更新 |
| `/learning/update/{update_id}` | `GET` | 无 | `{"status": str, "progress": float, "metrics": dict}` | 获取更新状态 |

### 4.5 领域 API

#### 4.5.1 领域适配器

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/domain/adapters` | `GET` | 无 | `{"adapters": List[str]}` | 列出适配器 |
| `/domain/adapters/{adapter_name}` | `POST` | `{"data": Any}` | `{"processed_data": Any, "time_taken": float}` | 使用适配器处理数据 |

### 4.6 监控 API

#### 4.6.1 指标

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/monitoring/metrics` | `GET` | 无 | `{"metrics": dict}` | 获取所有指标 |
| `/monitoring/metrics/{metric_name}` | `GET` | 无 | `{"value": float, "timestamp": str}` | 获取特定指标 |
| `/monitoring/metrics/{metric_name}/history` | `GET` | `?start_time=str&end_time=str` | `{"values": List[{"value": float, "timestamp": str}]}` | 获取指标历史 |

#### 4.6.2 统计

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/monitoring/stats` | `GET` | 无 | `{"stats": dict}` | 获取系统统计 |
| `/monitoring/stats/api` | `GET` | 无 | `{"api_stats": dict}` | 获取 API 统计 |
| `/monitoring/stats/inference` | `GET` | 无 | `{"inference_stats": dict}` | 获取推理统计 |

### 4.7 反馈 API

#### 4.7.1 反馈管理

| 端点 | 方法 | 参数 | 返回值 | 描述 |
|------|------|------|--------|------|
| `/feedback/submit` | `POST` | `{"user_id": str, "feedback": str, "rating": int, "context": dict}` | `{"feedback_id": str, "status": "submitted"}` | 提交反馈 |
| `/feedback/statistics` | `GET` | 无 | `{"statistics": dict}` | 获取反馈统计 |
| `/feedback/issues` | `GET` | `?limit=int` | `{"issues": List[dict]}` | 获取 top 问题 |

## 5. 交互逻辑

### 5.1 核心交互流程

#### 5.1.1 模型推理流程

1. **客户端**发送推理请求到 `/inference/predict` 端点
2. **接口层**接收请求并验证参数
3. **服务层**的 `InferenceEngine` 执行推理
4. **核心层**提供必要的工具和配置
5. **服务层**返回推理结果
6. **接口层**格式化响应并返回给客户端

#### 5.1.2 模型训练流程

1. **客户端**发送训练请求到 `/learning/train` 端点
2. **接口层**接收请求并验证参数
3. **服务层**的 `AutoLearningEngine` 开始训练
4. **核心层**提供必要的工具和配置
5. **服务层**定期更新训练状态
6. **客户端**通过 `/learning/train/{training_id}` 端点查询训练状态
7. **训练完成后**，**服务层**保存模型并返回训练结果

#### 5.1.3 反馈处理流程

1. **客户端**发送反馈到 `/feedback/submit` 端点
2. **接口层**接收请求并验证参数
3. **服务层**的 `UserFeedbackCollector` 收集反馈
4. **服务层**的 `AutoLearningEngine` 分析反馈并更新模型
5. **服务层**返回反馈提交结果

### 5.2 错误处理

- **400 Bad Request**：请求参数错误
- **401 Unauthorized**：未授权访问
- **403 Forbidden**：禁止访问
- **404 Not Found**：资源不存在
- **500 Internal Server Error**：服务器内部错误
- **503 Service Unavailable**：服务不可用

### 5.3 认证与授权

- **JWT Token**：用于 API 认证
- **API Key**：用于服务间通信
- **Role-based Access Control**：基于角色的访问控制
- **Rate Limiting**：API 速率限制

## 6. 接口版本控制

### 6.1 版本号规范

- **API 版本**：`v1`, `v2`, ...
- **端点格式**：`/api/v1/resource`
- **版本兼容性**：向后兼容

### 6.2 版本管理

- **主版本**：不兼容的 API 变更
- **次版本**：向后兼容的功能添加
- **补丁版本**：向后兼容的 bug 修复

## 7. 接口文档

- **Swagger UI**：`/docs`
- **ReDoc**：`/redoc`
- **OpenAPI JSON**：`/openapi.json`

## 8. 总结

ONEX 框架的接口设计遵循 RESTful API 规范，提供了完整的、层次分明的接口体系。从核心层到接口层，每个模块都有明确的接口定义和交互逻辑，确保了系统的可扩展性和可维护性。

通过标准化的接口设计，ONEX 框架为开发者提供了清晰的开发指南，降低了开发和集成的难度。同时，完善的错误处理和认证机制确保了系统的安全性和可靠性。

随着框架的演进，接口设计将不断优化和扩展，以适应新的业务需求和技术发展。