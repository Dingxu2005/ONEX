"""
通用工具函数

提供日志设置、JSON 操作、时间格式化等辅助功能。
"""

import json
import logging
import os
from datetime import datetime
from typing import Any, Dict, Optional


def setup_logging(
    log_file: Optional[str] = None,
    level: int = logging.INFO,
    format_str: Optional[str] = None,
) -> logging.Logger:
    """
    设置日志记录器

    Args:
        log_file: 日志文件路径（可选，默认输出到控制台）
        level: 日志级别
        format_str: 日志格式字符串

    Returns:
        配置好的 logger 实例
    """
    if format_str is None:
        format_str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

    logger = logging.getLogger("ml_pipeline")
    logger.setLevel(level)

    # 清除已有的 handler
    if logger.handlers:
        logger.handlers.clear()

    # 创建 formatter
    formatter = logging.Formatter(format_str)

    # 控制台 handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 文件 handler（如果指定了文件）
    if log_file:
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


def save_json(data: Any, path: str, ensure_ascii: bool = False, indent: int = 2) -> str:
    """
    保存数据到 JSON 文件

    Args:
        data: 要保存的数据
        path: 文件路径
        ensure_ascii: 是否转义非 ASCII 字符
        indent: 缩进空格数

    Returns:
        保存的文件路径
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=ensure_ascii, indent=indent)
    return path


def load_json(path: str) -> Any:
    """
    从 JSON 文件加载数据

    Args:
        path: 文件路径

    Returns:
        加载的数据
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"文件不存在：{path}")

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def format_time(seconds: float) -> str:
    """
    格式化时间为可读字符串

    Args:
        seconds: 秒数

    Returns:
        格式化后的时间字符串（如 "1h 23m 45s"）
    """
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)

    parts = []
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0 or hours > 0:
        parts.append(f"{minutes}m")
    parts.append(f"{secs}s")

    return " ".join(parts)


def print_separator(title: Optional[str] = None, char: str = "=", length: int = 60) -> None:
    """
    打印分隔线

    Args:
        title: 可选的标题文本
        char: 分隔线字符
        length: 分隔线总长度
    """
    if title:
        # 计算两侧的长度
        side_length = (length - len(title) - 2) // 2
        separator = char * side_length
        print(f"{separator} {title} {separator}")
        # 如果总长度是奇数，补一个字符
        if len(separator) * 2 + len(title) + 1 < length:
            print(char, end="")
        print()
    else:
        print(char * length)


def get_timestamp() -> str:
    """
    获取当前时间戳字符串

    Returns:
        格式化的时间戳字符串（如 "20240101_123456"）
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def ensure_dir(path: str) -> str:
    """
    确保目录存在，如果不存在则创建

    Args:
        path: 目录路径

    Returns:
        目录路径
    """
    os.makedirs(path, exist_ok=True)
    return path
