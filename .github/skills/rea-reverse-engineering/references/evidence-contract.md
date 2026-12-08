# 证据与交付契约

## 报告骨架

1. **范围与身份**：目标、哈希、封装/版本、授权边界、执行/上传状态。
2. **入口与边界图**：节点、调用边、跨进程/语言桥接、图覆盖限制。
3. **指定功能链**：用户动作至最终副作用，参数/返回/错误与证据。
4. **恢复清单**：原样文件、片段、整模块、新实现分别统计。
5. **验证结果**：检查方法、输入/输出哈希、退出码、范围与缺口。
6. **下一步**：仍缺的证据、可重试步骤、无需重做的有效缓存。

每项实质结论使用：

| ID | 结论 | 等级 | 文件/符号/引用证据 | 限制或下一验证 |
|---|---|---|---|---|
| E-01 | 保存会过滤 apiKey 再写临时 JSON | 事实（静态） | 实际文件、WebStore.save_preferences、指令偏移 | 未证明运行写入成功 |
| E-02 | 可能使用 Windows Credential Manager | 推测 | keyring 调用及可选后端引用 | 未确认实际选择的 backend |
| E-03 | 锁是否覆盖全部状态变更 | 未知 | 尚未解析的异常控制流 | 继续分析异常表与分支 |

例子不是目标证据；实际报告必须替换为真实定位，未知行号不编造。静态事实指代码包含行为，不保证运行时发生。用可点击文件链接，并解释反汇编里的路径可能仅来自编译时元数据。

## 输出目录（按任务需要创建）

```text
original/                # 解压原文，不运行
bytecode/application/    # 标记原始/合成 pyc 头
readable/frontend/
readable/python-fragments/
readable/python-model/<stage>/
disassembly/
evidence/
tools/                   # 仅本次必要、可复现脚本
preview/                 # 仅用户要求；与恢复代码区分
README.txt
```

不必为只读报告任务创建整个树；没有来源的文件不能放进“原始”目录。

## 机器可读清单建议

按能取得的事实填写，缺失用 `null` 并说明原因，不捏造字段：

```json
{
  "target_sha256": "<actual hash>",
  "target_executed": false,
  "target_uploaded": false,
  "tool": {"name": "<actual tool>", "version": "<actual version>"},
  "stage": "pilot",
  "records": [{
    "source": "<archive member or pyc>",
    "source_sha256": "<actual hash>",
    "symbol": "<actual qualname>",
    "source_line": null,
    "status": "draft",
    "output": "<relative output path>",
    "output_sha256": "<actual hash>",
    "verification": {
      "syntax_valid": false,
      "comparison_scope": "tool-internal only",
      "comparison_pass": false
    },
    "error": "<actual error>"
  }]
}
```

另外记录模型/tokenizer revision、可信哈希来源、加载与推理是否完成；最终依赖快照与首次快照分开。阶段错误日志保留历史，不覆盖成成功。

## 完成标准

- 请求只分析：提供有证据的有限结论即可，不擅自下载、提取或运行。
- 请求恢复：成功与失败都入清单，实际输出已验证；不能承诺恢复注释、源变量名、原始 Vue/TypeScript 工程或构建配置。
- 请求预览：交付新实现及明确范围；授权运行时验证最终包真实行为，未授权时明确未运行。
- 原文件哈希、来源及工具产物边界可复核。
