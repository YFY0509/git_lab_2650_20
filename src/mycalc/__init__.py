"""mycalc 包：提供基础计算功能"""
 
from .core import add, average
 
# 声明本包对外公开的接口
__all__ = ["add", "average"]
__version__ = "0.1.0"