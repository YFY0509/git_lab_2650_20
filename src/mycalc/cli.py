"""命令行入口模块，供 pyproject.toml 中的 scripts 配置调用"""
 
 
def main():
    """打印版本与简单计算结果，验证命令行入口是否生效"""
    from . import __version__, add
 
    print("mycalc 版本:", __version__)
    print("1 + 2 =", add(1, 2))
 
 
if __name__ == "__main__":
    main()