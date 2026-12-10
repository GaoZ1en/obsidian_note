# 原始来源与证据定位

本文件只记录实际读取、视觉核验或独立复算过的来源。arXiv 页码均指 PDF 页码；有印刷页码时同时列出。未读原刊内页的条目不冒称已核原刊定理。

## 1. 特征初值问题

### Rendall 与权威重述

- A. D. Rendall, *Reduction of the characteristic initial value problem to the Cauchy problem and its applications to the Einstein equations*, Proc. R. Soc. Lond. A **427** (1990) 221–239，[DOI](https://doi.org/10.1098/rspa.1990.0009)。
- 出版社提交的 [Crossref 原始摘要](https://api.crossref.org/works/10.1098/rspa.1990.0009) 明确两张横交零超曲面上的适定问题。未视觉核验 1990 原刊内页。
- 精确重述：D. Chruściel and J.-H. Paetz, *The many ways of the characteristic Cauchy problem*, [arXiv:1203.4534v2](https://arxiv.org/abs/1203.4534v2)，PDF p. 5，Thm 2.1 (Rendall)。已视觉核验。
- 数据：两支光滑横截正定度量族 $\gamma_{AB}$，在交面 $S$ 连续；$S$ 上光滑 $\Omega,\partial_1\Omega,\partial_2\Omega,f,f_A$，$\Omega f$ 无零；结论为适配调和规范内唯一光滑真空解，$\bar g_{AB}=\Omega^2\gamma_{AB}$、$g_{12}|_S=f$、$\zeta_A=f_A$。
- 注意：此处 $\Omega$ 是横截共形因子，不是本文 double-null lapse $A$；$f$ 是两参数切向量内积。

### Mars–Sánchez-Pérez 2023a

- M. Mars and G. Sánchez-Pérez, *Double Null Data and the Characteristic Problem in General Relativity*, [arXiv:2205.15267v2](https://arxiv.org/abs/2205.15267v2)，J. Phys. A 56 (2023) 035203，[DOI](https://doi.org/10.1088/1751-8121/acb098)。
- 已视觉核验 PDF p. 26，Def. 7.5，式 (122)–(124)：匹配诱导度规与切向 Ricci；特定 rigging 规范下两侧 torsion 项之和为 $-d\log|\mu|$，一侧 $Y$ 的角分量为另一侧 $K$ 的 $\mu^{-1}$ 倍，反之亦然。
- 已视觉核验 PDF p. 30，Thm 7.15，式 (142)：两份 characteristic hypersurface data 满足真空约束后，必要时截短数据，存在局部 $\Lambda$-vacuum development；同一数据的发展局部等距。四维取 $m=3$，本文取 $\Lambda=0$。

### Mars–Sánchez-Pérez 2023b

- M. Mars and G. Sánchez-Pérez, *Covariant Definition of Double Null Data and Geometric Uniqueness of the Characteristic Initial Value Problem*, [arXiv:2301.02722v2](https://arxiv.org/abs/2301.02722v2)，J. Phys. A 56 (2023) 255203，[DOI](https://doi.org/10.1088/1751-8121/acd312)。
- 已视觉核验 PDF p. 21，Def. 4.6，式 (69)–(72)：边界识别和法向识别下，匹配诱导度规、两个法向第二基本型、法联络 torsion 一形式、切向 Ricci。
- 已视觉核验 PDF p. 23，Defs. 4.9–4.10，式 (77)：$\mu=g(\nu,\underline\nu)|_S<0$，rigging 重标度 $\mu'=z^{-1}\underline z^{-1}\mu$，torsion 之和为 $-d\log|\mu|$。
- 已视觉核验 PDF p. 29，Thm 4.17，式 (97)：加真空约束后得局部 Einstein development。
- 已视觉核验 PDF p. 31，Def. 5.4、Thm 5.5：初始数据在微分同胚和 rigging gauge 意义下等距，则发展局部等距。
- Thm 4.15 的裸几何可嵌入性不等于 Einstein 可解性。

### Christodoulou 的设定

- D. Christodoulou, *The Formation of Black Holes in General Relativity*, [arXiv:0805.3880v1](https://arxiv.org/abs/0805.3880v1)，[DOI](https://doi.org/10.4171/068)。
- 已视觉核验 PDF pp. 68–69，§2.1，式 (2.1)–(2.10)：初始光锥内部截段严格平直，非平凡外段给共形几何，另一支是 Minkowski 区边界。
- 已视觉核验 PDF pp. 93–94，§2.2：列两支共形度量、角球完整度量、两 expansion、torsion；本例取欧氏圆球内外法向平均曲率及 $\zeta=0$，并明确把角面邻域唯一光滑解归于 Rendall。
- 已视觉核验 PDF p. 24，式 (19)–(23)：$g(L,\underline L)=-2\Omega^2$，短脉冲 seed 可向 $s\le0$ 光滑零延拓。
- 已视觉核验 PDF p. 75，式 (2.62) 与 p. 99，式 (3.20)：两初始支仿射参数选择分别使相应 $\Omega=1$，不是时空中处处为 1。
- 已视觉核验 PDF p. 580，Thm 16.1；p. 588，Thms 17.1–17.2。它们分别给出小能量条件下的光滑解/估计和 trapped-surface 形成，不是任意两支数据的唯一性定理。

## 2. 零边界作用量与辛结构

### Harlow–Wu

- D. Harlow and J.-q. Wu, *Covariant Phase Space with Boundaries*, [arXiv:1906.08616v4](https://arxiv.org/abs/1906.08616v4)。本地 PDF：`Drafts/Gravity formulation equivalence/sources/Harlow-Wu-1906.08616v4.pdf`。
- 已读取 PDF pp. 12–17：边界变分、$C$ 项、$\omega=\delta(\Theta-dC)$、$\widetilde\Omega=\int_\Sigma\omega$。
- 已读取 PDF pp. 28–30，§3.5：Einstein–GHY 的体势式 (3.40)、边界变分式 (3.43)、角点 $C$ 式 (3.45)、Dirichlet 条件式 (3.46)–(3.48)。
- 适用性限制：该 Einstein 例采用非零诱导度规的 spatial boundary；零边界需要额外 null boundary/corner 数据，不能直接套用其 GHY 项。

### Ciambelli–Freidel–Leigh

- L. Ciambelli, L. Freidel and R. G. Leigh, *Null Raychaudhuri: Canonical Structure and the Dressing Time*, [arXiv:2309.03932v3](https://arxiv.org/abs/2309.03932v3)。
- 已读取 PDF pp. 7–10，式 (15)–(45)：Carrollian canonical potential、boost charge、面积—unimodular 分解、角点 $\delta\alpha\wedge\delta\ln\Omega$。
- 已读取并视觉核验 PDF pp. 12–13、16，式 (60)–(73)：EH 势与 Carrollian 势的关系、null boundary Lagrangian、corner Lagrangian 和总辛形式。式 (73) 的 corner Lagrangian 为 $\ell_{\rm cor}=\epsilon_{\mathcal C}/(8\pi G)$；$(16\pi G)^{-1}$ 是总辛形式与 Carrollian 辛形式之差的系数。
- 已读取 PDF pp. 22–24，式 (140)、(156)、(165)：dressing time、clock 与 Raychaudhuri 约束、最终 spin-0 辛结构。其面积伙伴是 clock rate，expansion-density 伙伴是切面 clock 起点，不是简单面积—expansion 对。

### Reisenberger

- M. P. Reisenberger, *The Symplectic 2-form for Gravity in terms of Free Null Initial Data*, [arXiv:1211.3880v1](https://arxiv.org/abs/1211.3880v1)，Class. Quantum Grav. 30 (2013) 155022。
- 已视觉核验 PDF p. 13 式 (13)–(18)：$\lambda=-\ln|n_L\cdot n_R|$，以及 $\lambda=\ln|\partial_{\eta^R}\rho|+\ln|\partial_{\eta^L}\rho|-2\ln(2\rho_0)$。
- 已提取并视觉核验 PDF pp. 37–39，尤其 p. 38 式 (117)：每支自由零数据的辛形式含
  $$
  \frac1{16\pi G}\int_{S_0}\left(\delta_1\lambda\,\delta_2\rho_0+\cdots\right)-(1\leftrightarrow2),
  $$
  并含体内剪切/辐射项和角度—剪切混合项；两支相加为 $\omega_{\mathcal N}=\omega_R+\omega_L$。
- 式中 $\lambda=-\ln|n_L\cdot n_R|$。改用面积参数 $n_i=\partial_{\sqrt{\rho_i/\rho_0}}$ 时，
  $$
  \lambda=\ln|\theta_L\theta_R|-\ln(4A_{\mathcal C})
  $$
  （正交坐标约定），与本文固定极化下的 $\delta\rho_{\mathcal C}\wedge\delta\ln[4A_{\mathcal C}/|\theta_u\theta_v|]$ 相符。
- 该公式是自由零数据的真实场论出处，但不等于任意边界条件下的一对独立 Darboux 坐标；体内和末端项仍必须保留。

### Chandrasekaran–Flanagan

- V. Chandrasekaran and E. E. Flanagan, *Horizon Phase Spaces in General Relativity*, [arXiv:2309.03871v2](https://arxiv.org/abs/2309.03871v2)。
- 已读取 PDF pp. 25–34，§§4.1–4.5：maximal/restricted prephase spaces、null boundary symmetries、half-sided boosts 和 Weyl shocks。
- 已读取 PDF p. 61，Appendix C 式 (1)：光滑数据可通过 rescaling 选 $\kappa_\pm=0$、$m_{\mathcal C}=0$、$g^{+-}|_{\mathcal C}=-1$；这是有条件的规范选择。
- 已读取 PDF pp. 50–55，式 (7.21)–(7.46)：有限视界、线性化、晚时条件和边界选择下的 corner 辛结构。式 (7.44)–(7.45d) 给
  $$
  \mathcal A=\ln\sqrt q,\qquad \mathcal B=2b_r,\qquad
  \{\mathcal A(x),\mathcal B(y)\}=-16\pi G\,\delta^2(x,y).
  $$
- 已读取 PDF pp. 54–55 的讨论：half-sided boost 扩展加入 Weyl shock；$b_r=b_+-b_-$ 是相对 boost 参数，不等同于固定坐标标签下的光滑 $\ln A_{\mathcal C}$。

### Ciambelli–Klinger 2026

- L. Ciambelli and M. S. Klinger, *Quantization of Gravity on Null Hypersurfaces*, [arXiv:2607.07785v1](https://arxiv.org/abs/2607.07785v1)。
- 已读取并视觉核验 PDF pp. 10–17，§§2.1–2.2：CIVP 数据、Raychaudhuri/Damour、unimodular 分解、式 (25)–(29)。
- 已视觉核验 PDF p. 16 式 (28) 前的 $q^{ab}=\Omega^{d/2}\bar q^{ab}$：与 $q_{ab}=\Omega^{2/d}\bar q_{ab}$ 不相容，应为 $q^{ab}=\Omega^{-2/d}\bar q^{ab}$。修正后 spin-2 动量才是 $\Omega\bar\sigma^{ab}$ 型；原样代入会给四维中错误的 $\Omega^3$ 权重。
- 已视觉核验 PDF p. 16 式 (26)：按式 (25)、式 (27) 和 EH 势，$\tau_{ab}$ 应为 $(\sigma_{ab}-\mu q_{ab})/(8\pi G)$；原文印出的 $1/2$ 与后续势公式差因子 2。
- 已读取 PDF p. 8 式 (7)、p. 17 §2.3 和 pp. 35–40 §5：两支共享的 $\Omega,\pi_a$ 必须识别，两 expansion 不自动识别；最终 matched-pair gluing 是条件性提案，中心 cross-expansion 核未从一般双零 CPS 数据算出。

## 3. 证据等级

- **视觉核验**：上述标注“已视觉核验”的公式页。
- **文本提取定位**：用于搜索和导航，不单独作为精确公式证据。
- **独立复算**：本文 double-null Ricci 分量和 symplectic potential 的 Wolfram 复算见 `../verification.md` 与 `../checks/`。
- **未解决**：一般光滑双零数据的完整量子 gluing 代数；约束异常；面积—boost 对在最终规范商中的普遍地位。
