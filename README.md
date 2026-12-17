# 22 · Separating hypotheses with an interchange intervention

**用交换干预区分两种解释**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#22) · Python 3.12 · Standard library · 标准库

两位研究者都能准确预测档案员是否给出年份。一位说自己找到了「封存」，另一位说那是「无法作答」。选哪两份档案做一次交换，能让他们意见相反？

Two researchers predict perfectly whether the archivist will give a year. One calls a hidden state “sealed.” The other calls it “cannot answer.” Which pair of records will make them disagree about a swap?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO z`。把供体与接收状态的差投影到 r 上，再将投影加回接收状态。零向量对照应保持状态不变。 将 `todo("z")` 替换为你的表达式。

Find `# TODO z` in `lab.py`. Project the donor-minus-recipient difference onto axis r and add it to the recipient. Preserve the state for the zero control. Replace `todo("z")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

只看应当翻转的配对时，哪种操作受影响最明显？

Which intervention loses the most when scoring only required flips?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
