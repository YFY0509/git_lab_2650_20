"""基础计算模块，演示模块与包的组织方式"""
 
 
def add(a, b):
    """返回两个数之和"""
    return a + b
 
 
def average(numbers):
    """返回列表中所有数的平均值，空列表返回 0"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)