import sys
import time
from pathlib import Path
from typing import List

import fitz  # PyMuPDF

# 输出图片清晰度（每英寸像素），可按需调整
DPI = 200


def ask_folder() -> Path:
    """弹出选择目录对话框。
    若命令行传入有效文件夹路径，则优先使用命令行参数。
    """
    # 如果通过命令行传入路径，优先使用
    if len(sys.argv) >= 2:
        arg_path = Path(sys.argv[1]).expanduser()
        if arg_path.is_dir():
            return arg_path

    # 否则使用系统目录选择对话框
    import tkinter as tk
    from tkinter import filedialog

    root = tk.Tk()
    root.withdraw()
    folder = filedialog.askdirectory(title="选择包含PDF的文件夹")
    root.destroy()
    if not folder:
        sys.exit(0)
    return Path(folder)


def find_pdfs(base_dir: Path) -> List[Path]:
    return sorted(base_dir.rglob("*.pdf"))


def count_pages(pdfs: List[Path]) -> int:
    total = 0
    for p in pdfs:
        try:
            with fitz.open(p) as doc:
                total += doc.page_count
        except Exception:
            # 跳过无法打开的文件
            pass
    return total


def ensure_output_dir(base_dir: Path, pdf_path: Path) -> Path:
    base = pdf_path.stem
    candidate = base_dir / f"{base}_jpg"
    idx = 2
    while candidate.exists():
        candidate = base_dir / f"{base}_jpg_{idx}"
        idx += 1
    candidate.mkdir(parents=True, exist_ok=False)
    return candidate


def print_progress(current: int, total: int, current_file: str, page_in_file: int, pages_in_file: int) -> None:
    msg = (
        f"处理: {current_file}  页: {page_in_file}/{pages_in_file}  |  总进度: {current}/{total}"
    )
    # 用回车覆盖同一行，避免刷屏
    print(msg.ljust(100), end="\r", flush=True)


def convert_folder(base_dir: Path) -> None:
    print(f"目标目录: {base_dir}")
    pdfs = find_pdfs(base_dir)
    if not pdfs:
        print("未找到任何 PDF 文件，程序结束。")
        return

    total_pages = count_pages(pdfs)
    if total_pages == 0:
        print("找到 PDF，但页数统计为 0，可能文件损坏或加密。")
        return

    current = 0
    for pdf in pdfs:
        try:
            with fitz.open(pdf) as doc:
                out_dir = ensure_output_dir(base_dir, pdf)
                pages_in_file = doc.page_count
                for i in range(pages_in_file):
                    page = doc.load_page(i)
                    zoom = DPI / 72.0
                    mat = fitz.Matrix(zoom, zoom)
                    pix = page.get_pixmap(matrix=mat, alpha=False)
                    out_file = out_dir / f"page_{i + 1}.jpg"
                    pix.save(str(out_file))
                    current += 1
                    print_progress(current, total_pages, pdf.name, i + 1, pages_in_file)
        except Exception as e:
            print(f"\n跳过文件: {pdf.name}，原因: {e}")
            continue

    # 打印最终状态并换行
    print("".ljust(100), end="\r")
    print(f"转换完成，共输出 {current} / {total_pages} 页。")


def main():
    folder = ask_folder()
    convert_folder(folder)


if __name__ == "__main__":
    main()