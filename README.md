\# mycalc



Python 包管理实训项目。



\## 环境要求

\- Python 3.15

\- Windows



\## 运行步骤

1\. 打开 PowerShell，进入项目：

```powershell

cd D:\\pkg\_lab\_20

```



2\. 创建虚拟环境：

```powershell

python -m venv .venv

```



3\. 安装依赖：

```powershell

.\\.venv\\Scripts\\python.exe -m pip install --upgrade pip

.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt

```



4\. 安装项目：

```powershell

.\\.venv\\Scripts\\python.exe -m pip install -e .

```



5\. 运行程序：

```powershell

mycalc

```



预期结果：

```text

mycalc 版本: 0.1.0

1 + 2 = 3

```



6\. 运行测试：

```powershell

.\\.venv\\Scripts\\python.exe -m pytest

```



\## 项目结构

```text

pkg\_lab\_20/

├── src/mycalc/

│   ├── \_\_init\_\_.py

│   ├── core.py

│   └── cli.py

├── tests/

│   └── test\_core.py

├── pyproject.toml

├── requirements.txt

├── README.md

└── .gitignore

```

