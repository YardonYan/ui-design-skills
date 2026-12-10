"""统计目录体积

记录于 2026-12-10。可直接复制使用，无需第三方依赖。
"""

from pathlib import Path


def dir_size(root: str | Path) -> int:
    """递归统计目录下所有文件的总字节数，跳过无法访问的路径。"""
    total = 0
    for path in Path(root).rglob("*"):
        try:
            if path.is_file():
                total += path.stat().st_size
        except OSError:
            continue
    return total

