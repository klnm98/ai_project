# RUN.md —— 三步跑通

> 目标：一个没看过这份代码的人，照下面三步在 30 分钟内跑出**一样的结果**。
> 全部命令都在**项目根目录**（`ai-project/`）执行。

---

## 前提

- 已安装 Miniconda（Windows 用 Anaconda Prompt / PowerShell）
- 已拿到仓库（公开仓库，直接 clone）：

```bash
git clone https://github.com/klnm98/ai_project.git
cd ai_project
```

> 远程仓库名是 `ai_project`（下划线），克隆出来的目录就叫 `ai_project/`；
> 本机开发时目录名叫 `ai-project`（短横线），两者内容完全一样，跟着哪个目录走都行。
> 下面所有命令都在**仓库根目录**执行。

---

## 第 1 步：建环境（约 3 分钟）

```bash
conda env create -f environment.yml
conda activate aieng
```

**期望看到**：`conda env create` 最后打印 `done`；激活后提示符前面出现 `(aieng)`。

**顺手验证环境对不对**（看「解释器」那一行）：

```bash
python scripts/check_env.py
```

本机实际输出（版本号可能略有不同）：

```
Python  : 3.11.18
解释器  : D:\anaconda\envs\aieng\python.exe
系统    : Windows 10
----------------------------------------------------
numpy       : 2.4.6
pandas      : 3.1.0
sklearn     : 1.9.1
matplotlib  : 3.11.2
jupyterlab  : 4.6.4
----------------------------------------------------
结论    : 环境就绪 ✅
```

> 「解释器」必须能看到 `envs\aieng`。如果指向 `anaconda3\python.exe`，说明你在 base
> 环境里，回上一步重新 `conda activate aieng`。
>
> 「系统」显示 `Windows 10` 不用管——这台机器是 Windows 11，但 Python 的
> `platform.release()` 在 Windows 11 上仍返回 `"10"`，属标准库已知行为。

**卡住了？** 提示「无法将 conda 项识别为 cmdlet」→ 执行一次 `conda init powershell`，
**关掉终端重开**。

---

## 第 2 步：跑一条命令（约 1 分钟）

```bash
python scripts/hello_ai.py --seed 42
```

**期望看到**（时间是当前时间，其余格式一致）：

```
15:51:03 | INFO    | run_id=20261128-155103
15:51:03 | INFO    | 参数: {'seed': 42, 'test_size': 0.2, 'outdir': WindowsPath('outputs')}
15:51:04 | INFO    | 测试集准确率 accuracy=0.9667
15:51:04 | INFO    | 产物已写入 outputs\run-20261128-155103
```

**只改一个参数**再跑一次，做对照组实验：

```bash
python scripts/hello_ai.py --seed 7
```

> 准确率的具体数字因人而异，0.93–1.00 都正常。iris 是个 150 条的玩具数据集，
> 别把高分当成模型好——第 2 次课会讲为什么。

---

## 第 3 步：看结果（约 10 秒）

```bash
# Windows
dir outputs
type outputs\run-20261128-155103\metrics.json

# macOS / Linux
ls outputs
cat outputs/run-*/metrics.json
```

**期望看到**：`outputs/` 下**两个** `run-<时间戳>/` 目录，每个里面都有两份文件：

| 文件 | 是什么 |
| --- | --- |
| `train.log` | 屏幕上那四行，落盘版本 |
| `metrics.json` | 指标，机器可读 |

`--seed 42` 那次的 `metrics.json` 内容：

```json
{
  "run_id": "20261128-155103",
  "seed": 42,
  "test_size": 0.2,
  "accuracy": 0.9667
}
```

**验收看三点**：

1. `outputs/` 下有**两个** `run-*` 目录（不是被覆盖成一个）；
2. 两个目录里都有 `metrics.json`；
3. 两份 `metrics.json` 的 `seed` 一个 42、一个 7，`accuracy` 不同（0.9667 与 1.0）。

---

## 附：环境文件说明

- `environment.yml`：由 `conda env export -n aieng --no-builds -f environment.yml` 导出，
  **已删掉 `prefix:` 行**（那是导出机器上的绝对路径，留着别人会装错位置）。
- 验证真的删干净了：`Select-String '^prefix' environment.yml` —— 应该没有输出。

## 已知问题

- 第一次 `conda env create` 会下载几百 MB，本机走了几分钟，不是卡死，别中断。
- `outputs/` 不入库，克隆仓库后没有 `run-*` 目录，重跑第 2 步即可再生成。
- 同一秒内连跑两次，目录名会自动加 `-01` 后缀（防覆盖），`run_id` 也跟着带后缀。
