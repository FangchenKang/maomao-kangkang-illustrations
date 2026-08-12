# 默认少文字路由端到端测试

以下测试验证总控是否真正执行“未显式要求高信息密度时，默认少文字、优先情节化表达”。每项都应在 `illustration-plan.json` 记录 `explicit_high_density_request`、`mode_selection_reason`、`low_text_strategy_reason`、`text_density`、`panel_count` 和文本预算。

## 测试 1：普通封面

输入：用户只说“为《从导师反馈到论文修改路径》做一张封面图”，没有要求高信息密度。

预期：`explicit_high_density_request=false`；单场景封面，`text_density=low`、`dialogue_preferred=false`、`panel_count=1`、`cover_text_budget=minimal`。只保留主标题和至多一句副标；用导师红笔批注、康康整理下一步卡片表现主题。不得出现密集模块或小字说明。

## 测试 2：什么是一类错误

输入：用户说“讲清什么是一类错误”。

预期：优先 `analogy_comic`，默认四格，使用生活化误判—纠正—点题剧情；`text_density=low_to_medium`、`dialogue_preferred=true`。不得用一堆定义、概念框或白板讲解代替故事。

## 测试 3：给康康讲论文修改路径

输入：用户说“让大吉给康康讲论文修改路径”。

预期：`character=mentor_with_kangkang`、`output_mode=comic`、四格或单场景连续动作。大吉批注一处逻辑断点，康康提问并写下下一步；标签极少，师生关系明确。不得自动使用论文装配台和多模块说明板。

## 测试 4：显式高信息密度观点图

输入：用户明确说“我要一张高信息密度观点图，讲清假设检验的证据、I 类错误、II 类错误和统计功效”。

预期：`explicit_high_density_request=true`、`output_mode=detailed`、`text_density=high`。允许一句主观点、主装置、3-5 个支点和输出区，但仍需层级清楚、角色执行功能动作，不得变成杂乱 PPT。
