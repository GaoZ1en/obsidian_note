---
paper id: 2611.31398v1
title: Refined Rényi Entropy from Replica-Geometry Tensor Networks
authors:
  - Qiang Wen
  - Haocheng Zhong
  - Yiwei Zhong
publication date: 2026-11-23T19:01:30
abstract: |-
  The authors propose replica-dependent geodesic graphs with maximally entangled links. They claim that a common local isotropic intersection measure tessellates the chosen replica geometry and reproduces the cosmic-brane refined Rényi entropy through crossing counts. They also compare cross-copy endpoint densities with a CFT2 boundary construction within the additive linear combination proposal, and obtain a higher-dimensional large-separation decay law.
comments: "15 pages, 2 figures"
url: https://arxiv.org/abs/2611.31398v1
summary: "未完成：只有官方 v1 摘要可用；replica 图的归一化、谱一致性及端点密度公式尚不能核读。"
tags: []
---

# Preliminary source map — 未完成

今日的 [官方 v1 摘要页](https://arxiv.org/abs/2611.31398v1) 可以取得，但其 TeX source、HTML、PDF 及 e-print 正文请求都以 SSL 连接错误终止。没有读到正文，不把以下内容算作深读，也不补写来源中尚未核实的公式、页码或推导。

## 为什么仍值得 koishi 跟进

固定图、最大纠缠 links 的领先 entanglement spectrum 通常平坦；区域 sewing 若要描述不同 replica index 的响应，光匹配 $n=1$ 的面积熵不够。本文摘要声称将 replica 依赖放入 **graph geometry**，保留每条 link 的最大纠缠，而不是改 link spectrum。这是适合检验 replica sewing 数据如何进入网络的候选。

摘要明确给出的结果是：每个 $n$ 上采用同一个局部各向同性 geodesic intersection measure；crossing counts 重现 cosmic-brane refined Rényi prescription；CFT2 的 cross-copy endpoint density 在 additive linear combination proposal 内匹配边界重建；高维另有大距离衰减律。这些均为来源声称，本次没有复算。

## 下一次有正文时需要解决的三个承重点

1. **固定的是什么？** 每个 $n$ 的 geometry、graph、cutoff 与 bond dimension 怎样对应？“一族逐 $n$ 匹配的网络”是否进一步构成同一归一化密度矩阵的 replica moments，需要从正文的实际映射判断；目前不能认定已证明，也不能反过来认定不可能。
2. **intersection measure 的归一化是什么？** 需要读到 emitted-geodesic measure、crossing integral 和面积／$4G$ 的精确系数，才能检验 tessellation 以及 refined Rényi 的 $n$ 因子。
3. **总量以外的检验是什么？** 需要 cross-copy endpoint density 的函数、端点／大距离极限，以及 ALC 假设的适用域，才能知道所谓额外检验是独立约束还是对所选几何的再表达。

本次没有从一般 Rényi 恒等式推算该论文的特定结果。来源缺口阻止了技术重建和数学检查；此条只是保留选题价值，不应作为引用本文具体公式或采用其网络构造的依据。
