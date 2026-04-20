# DES / AES 可视化复现项目

这是一个面向课程展示和答辩的 Jupyter 项目，核心目标是用中文说明 DES 与 AES 的加密、解密和逐轮中间状态。

## 项目结构

- `src/`: DES / AES 实现、输入校验与可视化辅助函数
- `notebooks/`: `DES.ipynb` 与 `AES.ipynb` 展示 Notebook
- `examples/`: 固定演示输入与标准测试向量
- `assets/`: 展示素材占位目录
- `tests/`: 基础正确性与输入校验测试

## 快速开始

1. 进入项目目录
2. 运行测试

```bash
python3 -m unittest discover -s tests
```

3. 如需打开 Notebook，可安装 Jupyter

```bash
python3 -m pip install notebook
jupyter notebook notebooks
```

## 支持范围

- DES 单块加密 / 解密
- AES-128 单块加密 / 解密
- 十六进制输入校验
- 教学级中间状态追踪

## 默认演示向量

- DES 明文：`0123456789ABCDEF`
- DES 密钥：`133457799BBCDFF1`
- AES 明文：`00112233445566778899AABBCCDDEEFF`
- AES 密钥：`000102030405060708090A0B0C0D0E0F`
