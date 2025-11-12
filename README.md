# pdf2jpg

将文件夹内所有 PDF 的每一页转换为 JPG（命令行进度）。

## 运行

- 方式一：命令行指定目录（无对话框）
  - `python main.py "C:\\路径\\到\\目标文件夹"`
- 方式二：不传参数，启动后弹出选择目录对话框
  - `python main.py`

## 打包为 Windows 可执行文件（.exe）

### 一键打包

- 在 PowerShell/CMD 下运行：`\.\build.bat`
- 若终端为 Git Bash，建议运行：`python build.py`
- 生成的 exe 在 `dist\pdf2jpg.exe`

### 手动打包（可替代）

1. 安装打包工具：`pip install pyinstaller`
2. 打包命令（保留控制台输出）：
   - `pyinstaller -F -n pdf2jpg --collect-all fitz --collect-all pymupdf main.py`
3. 生成结果：`dist\pdf2jpg.exe`

> 注：`--collect-all fitz/pymupdf` 用于确保 PyMuPDF 的二进制与资源被正确打包。

## 使用说明

- 进度以单行在命令行显示：`处理: xxx.pdf  页: 3/10  |  总进度: 27/120`
- 完成后输出：`转换完成，共输出 X / Y 页。`
- 清晰度在 `main.py` 顶部 `DPI = 200` 可调整。

## 常见问题

- 首次运行缺少 VC 运行库：请安装 "Microsoft Visual C++ Redistributable 2015-2022"。
- 杀毒软件误报：建议对 exe 进行签名或添加信任/白名单。
- 打包失败：请确认 Python 和依赖版本，或在命令中添加 `--clean` 清理缓存后重试。