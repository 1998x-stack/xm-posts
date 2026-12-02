# ReAct vs Reflexion

交互解读 ReAct (Yao et al., 2022/2023) 与 Reflexion (Shinn et al., NeurIPS 2023)，重点区分单次任务内部的 Thought–Action–Observation 反馈与跨次尝试的评估、反思和情景记忆。

- 打开 `index.html`：密室情境中的 ReAct/Reflexion 模式切换、轨迹步进和记忆开关。全部图文与交互本地运行。
- `assets/*.svg`：正文两幅教学图的独立版本，用于封面和单独预览。
- `evidence.json`：论文机制与教学简化的出处台账。
- `demo.py`、`test_demo.py`：不调用 LLM 的确定性示例，`python -m pytest -q test_demo.py`。

密室密码与成功/失败轨迹为**教学模拟**，不能作为 ReAct/Reflexion 的实验指标。本文是两篇已有专题文章的补充比较，不取代详细的 ReAct 与 Reflection 论文解读。
