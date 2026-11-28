# ai-project

《AI算法工程实践》第 1 次课上机项目：开发环境搭建与第一个 AI 程序。

- 环境：conda 环境 `aieng`（Python 3.11.18），依赖见 [`environment.yml`](environment.yml)
- 复现步骤：见 [`RUN.md`](RUN.md)（三步跑通）
- 环境证据：见 [`环境配置说明.md`](环境配置说明.md)
- 远程仓库：<https://github.com/klnm98/ai_project>（仓库名 `ai_project`；本地目录名 `ai-project` 只是习惯叫法）

---

## 目录结构

```
ai-project/
├── README.md               ← 本文件
├── RUN.md                  ← 三步跑通说明（别人照做能跑）
├── environment.yml         ← conda 环境清单（已删 prefix 行）
├── 环境配置说明.md           ← 环境自检截图 + 环境清单
├── .gitignore              ← 数据与产物永不入库
├── src/                    ← 源码（第 2 次课从 src/data.py 起）
│   └── .gitkeep
├── scripts/
│   ├── check_env.py        ← 环境自检（任务 A8）
│   └── hello_ai.py         ← 第一个 AI 程序（任务 C）
├── configs/                ← 实验配置
│   └── .gitkeep
├── reports/                ← 实验报告、证据
│   ├── .gitkeep
│   ├── env_check.txt           ← check_env.py 的真实输出
│   ├── env_check.png           ← 终端实拍截图（任务 A9 证据，含「解释器」行）
│   ├── git_log.png             ← `git log --oneline` 截图（提交物 #5）
│   ├── metrics_seed42.json     ← outputs/run-20261128-155103/metrics.json 的提交副本
│   └── metrics_seed7.json      ← outputs/run-20261128-155106/metrics.json 的提交副本
├── notebooks/              ← 探索性 notebook
│   └── .gitkeep
├── data/                   ← 数据（**不入库**）
│   ├── raw/                ← 原始数据，只读不改
│   ├── interim/            ← 中间结果
│   └── processed/          ← 清洗后的数据
└── outputs/                ← 运行产物（**不入库**，可重生成）
    ├── logs/
    ├── models/
    ├── run-20261128-155103/    ← seed=42
    │   ├── train.log
    │   └── metrics.json
    └── run-20261128-155106/    ← seed=7
        ├── train.log
        └── metrics.json
```

> `data/` 与 `outputs/` 在 `.gitignore` 里，`git status` 永远看不到它们——这是对的。

---

## 快速开始

```bash
conda env create -f environment.yml
conda activate aieng
python scripts/check_env.py            # 看到「环境就绪 ✅」
python scripts/hello_ai.py --seed 42   # 一次运行 = 一个 run 目录
```

完整说明与预期输出见 [`RUN.md`](RUN.md)。

---

## 两次运行记录（对照实验的雏形）

| 项 | 第 1 次运行 | 第 2 次运行 |
| --- | --- | --- |
| 目录名 | `run-20261128-155103` | `run-20261128-155106` |
| `seed` | 42 | 7 |
| `test_size` | 0.2 | 0.2 |
| `accuracy` | 0.9667 | 1.0000 |

**一句话说明变化**：只把 `--seed` 从 42 改成 7，其余参数一字未动，测试集准确率从 0.9667
升到 1.0000（30 条测试样本里少错了 1 条）。数字变好了，但**不是模型变强了**——见下方已知问题第 1 条。

> 这两份 `metrics.json` 由脚本落盘在 `outputs/run-*/` 下（`outputs/` 不入库，可重生成），
> 提交副本已原样拷到 [`reports/metrics_seed42.json`](reports/metrics_seed42.json) 与
> [`reports/metrics_seed7.json`](reports/metrics_seed7.json)，与 `outputs/` 里的逐字一致。

---

## 约定

**目录**：数据进 `data/`，产物进 `outputs/`，代码进 `scripts/` 或 `src/`，说明进 `reports/`。

**提交信息前缀**：

| 前缀 | 用于 | 例子 |
| --- | --- | --- |
| `feat:` | 新功能、新脚本 | `feat: 添加首个可运行程序` |
| `fix:` | 修 bug | `fix: 修正路径写死的问题` |
| `docs:` | 文档 | `docs: 补充环境清单与跑通说明` |
| `exp:` | 一次实验 | `exp: 逻辑回归 改种子 准确率 +3.4%` |
| `chore:` | 杂务 | `chore: 更新 .gitignore` |

**两条铁律**：数据永不入库，密钥永不入库。

---

## 已知问题

1. **iris 是玩具数据集，准确率不能当模型好坏看。**
   150 条样本、`test_size=0.2` 只有 30 条测试集，**一条样本就是 3.3 个百分点**。
   `--seed 7` 反而比 `--seed 42` 高（1.0000 vs 0.9667），完整复现了「同一份代码换个划分就换个分数」。
   所以本项目的准确率只能当「实验记录」，不能当「效果结论」——第 2 次课会讲怎么处理。
2. **`check_env.py` 在 Windows 11 上会打印「系统 : Windows 10」。**
   这是 Python 标准库 `platform.release()` 的已知行为（Win11 的 release 仍返回 `"10"`），
   不影响「解释器」那一行的验收作用。想显示 11 得改用 `sys.getwindowsversion().build >= 22000` 判断。
3. **同一秒内连续跑两次会自动加 `-01` 后缀。**
   目录名变成 `run-20261128-155103-01`，`run_id` 也跟着带后缀。这是防覆盖的设计，不是 bug。
4. **`outputs/` 不入库，克隆仓库后没有 `run-*` 目录。**
   重跑 `python scripts/hello_ai.py --seed 42` 即可再生成；两份 `metrics.json` 的提交副本在
   [`reports/`](reports) 下。
5. **`reports/env_check.png` 里「环境就绪」后面没有 ✅。**
   传统 conhost 用点阵字体，没有 `✅`（U+2705）字形，该字符显示为空白；脚本退出码是 0，
   缺包时打印的是「缺包，请按讲义 5.3 安装 ❌」而不是「环境就绪」。
