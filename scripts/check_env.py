"""环境自检：打印关键版本，确认环境就绪。用法：python scripts/check_env.py"""
import importlib
import platform
import sys

# Windows 控制台默认是 GBK 编码，直接输出中文符号可能抛 UnicodeEncodeError，
# 这里先统一成 UTF-8，并用 errors="replace" 兜底（乱码总比崩溃好）。
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

PKGS = ["numpy", "pandas", "sklearn", "matplotlib", "jupyterlab"]


def main() -> int:
    print(f"Python  : {sys.version.split()[0]}")
    print(f"解释器  : {sys.executable}")
    print(f"系统    : {platform.system()} {platform.release()}")
    print("-" * 52)
    ok = True
    for name in PKGS:
        try:
            mod = importlib.import_module(name)
            print(f"{name:<12}: {getattr(mod, '__version__', 'unknown')}")
        except ImportError:
            ok = False
            print(f"{name:<12}: 未安装 ❌")
    print("-" * 52)
    print("结论    :", "环境就绪 ✅" if ok else "缺包，请按讲义 5.3 安装 ❌")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
