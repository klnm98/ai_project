"""第 1 次课示例：一个「可复现」的最小 AI 程序。

只演示工程外壳（参数、种子、日志、产物），不解释算法——算法放到第 2 次课。
用法：python scripts/hello_ai.py --seed 42
"""
from __future__ import annotations

import argparse
import json
import logging
import random
import sys
from datetime import datetime
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="第 1 次课示例程序")
    p.add_argument("--seed", type=int, default=42, help="随机种子")
    p.add_argument("--test-size", type=float, default=0.2, help="测试集比例")
    p.add_argument("--outdir", type=Path, default=Path("outputs"), help="产物目录")
    return p.parse_args()


def make_run_dir(outdir: Path) -> tuple[str, Path]:
    """每次运行一个独立目录。同一秒内跑两次也要分开，否则会覆盖上次的结果。"""
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    run_id, n = stamp, 0
    while (outdir / f"run-{run_id}").exists():
        n += 1
        run_id = f"{stamp}-{n:02d}"
    run_dir = outdir / f"run-{run_id}"
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_id, run_dir


def setup_logger(logfile: Path) -> logging.Logger:
    logger = logging.getLogger("hello_ai")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)-7s | %(message)s", datefmt="%H:%M:%S"
    )
    fh = logging.FileHandler(logfile, encoding="utf-8")
    fh.setFormatter(fmt)
    sh = logging.StreamHandler(sys.stdout)
    sh.setFormatter(fmt)
    logger.handlers[:] = [fh, sh]
    return logger


def set_seed(seed: int) -> None:
    """固定所有能固定的随机源。第 3 次课加上 torch 的两行。"""
    random.seed(seed)
    np.random.seed(seed)


def main() -> int:
    args = parse_args()
    run_id, run_dir = make_run_dir(args.outdir)

    log = setup_logger(run_dir / "train.log")
    log.info("run_id=%s", run_id)
    log.info("参数: %s", vars(args))
    set_seed(args.seed)

    # ↓↓↓ 算法本体：只有这 4 行，第 2 次课再拆开讲 ↓↓↓
    from sklearn.datasets import load_iris
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score
    from sklearn.model_selection import train_test_split

    X, y = load_iris(return_X_y=True)
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=args.test_size, random_state=args.seed, stratify=y
    )
    clf = LogisticRegression(max_iter=1000, random_state=args.seed).fit(X_tr, y_tr)
    acc = accuracy_score(y_te, clf.predict(X_te))
    # ↑↑↑ 算法本体结束 ↑↑↑

    log.info("测试集准确率 accuracy=%.4f", acc)
    (run_dir / "metrics.json").write_text(
        json.dumps(
            {"run_id": run_id, "seed": args.seed,
             "test_size": args.test_size, "accuracy": round(acc, 4)},
            ensure_ascii=False, indent=2,
        ),
        encoding="utf-8",
    )
    log.info("产物已写入 %s", run_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
