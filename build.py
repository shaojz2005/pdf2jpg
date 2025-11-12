import subprocess
import sys
from pathlib import Path
import venv

ROOT = Path(__file__).parent.resolve()
VENV_DIR = ROOT / "venv"
PY_EXE = VENV_DIR / "Scripts" / "python.exe"


def ensure_venv():
    if not PY_EXE.exists():
        print("创建虚拟环境 venv …")
        venv.EnvBuilder(with_pip=True).create(str(VENV_DIR))


def run(cmd):
    print("> " + " ".join(cmd))
    subprocess.check_call(cmd)


def main():
    ensure_venv()

    # 升级 pip 并安装依赖
    run([str(PY_EXE), "-m", "pip", "install", "--upgrade", "pip"])
    run([str(PY_EXE), "-m", "pip", "install", "-r", str(ROOT / "requirements.txt")])
    run([str(PY_EXE), "-m", "pip", "install", "pyinstaller"])

    # 打包，保留控制台输出
    run([
        str(PY_EXE), "-m", "PyInstaller",
        "-F", "-n", "pdf2jpg",
        "--collect-all", "fitz",
        "--collect-all", "pymupdf",
        str(ROOT / "main.py"),
    ])

    print(f"\n构建完成，可执行文件位于: {ROOT / 'dist' / 'pdf2jpg.exe'}")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        print(f"打包失败，退出码: {e.returncode}")
        sys.exit(e.returncode)