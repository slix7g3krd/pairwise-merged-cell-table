# pairwise-merged-cell-table

## 领域

应用开发

## 主题

合并单元格表格渲染

## 说明

行高按最大内容、渲染按跨视口范围、编辑按目标单元格。

## 目录

- `web/__init__.py`
- `web/mergedcell.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_mergedcell.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
