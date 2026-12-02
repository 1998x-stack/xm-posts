# ReAct vs Reflexion

交互解读 ReAct (Yao et al., 2022/2023) 与 Reflexion (Shinn et al., NeurIPS 2023)，重点区分单次任务内部的 Thought–Action–Observation 反馈与跨次尝试的评估、反思和情景记忆。

- 打开 `index.html`：密室情境中的 ReAct/Reflexion 模式切换、轨迹步进和记忆开关。全部图文与交互本地运行。
- `assets/*.svg`：双层循环、嵌套运行时及密室场景三幅独立 SVG，用于封面和单独预览。
- `evidence.json`：论文机制与教学简化的出处台账。
- `demo.py`、`test_demo.py`：不调用 LLM 的确定性示例，`python -m pytest -q test_demo.py`。

密室密码与成功/失败轨迹为**教学模拟**，不能作为 ReAct/Reflexion 的实验指标。本文是两篇已有专题文章的补充比较，不取代详细的 ReAct 与 Reflection 论文解读。

## 交互检查路径

1. 打开文章并选择 ReAct；逐步前进，观察一次 trial 内的 Thought → Action → Observation。
2. 切换 Reflexion，保持「读取上次经验」启用；第一次 trial 失败后查看 Memory，再观察第二次 trial 成功。
3. 关闭记忆开关并重置；第二次 trial 将按固定示例再次失败，验证是策略记忆改变了轨迹而非环境预设改变。
4. 检查键盘可访问性、打印样式、1440/768/390/360px 布局，以及独立 SVG 能否打开。

这些检验仅验证教学模拟的内部一致性，不证明任何真实 Agent 的泛化性能。
