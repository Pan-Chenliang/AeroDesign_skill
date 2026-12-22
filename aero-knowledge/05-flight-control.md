# 稳定性、配平与操纵

参考 Raymer 第六版 Ch.16 和 [Aircraft Flight Mechanics 纵向稳定性](https://aircraftflightmechanics.com/StaticStability/LSS.html)。先记录速度、高度、动力、襟翼、起落架、重量、重心和控制律状态。下式为配平点附近的一阶模型，舵面固定，角导数按 rad⁻¹。

## 1. 符号、力与力矩

### 1.1 统一坐标

- 几何站位 $x$ 从同一基准向后为正，$h=(x-x_{LE,\bar c})/\bar c$。$h_g,h_w,h_h$ 分别为重心、翼身组合体气动中心和尾翼气动中心的无量纲站位。
- 升力向上、俯仰力矩抬头为正。后置平尾 $l_h=x_{ac,h}-x_{cg}>0$，尾翼升力为正产生低头力矩。约定升降舵后缘下偏为正，使用外部导数时先统一符号。
- $q$ 为自由流动压，$\eta_h=q_h/q$ 为尾翼动压比，$\tau=\eta_h S_h/S$。$C_{L_h}$ 基于局部 $q_h,S_h$，翼身 $C_{L_w}$ 和总 $C_L$ 基于 $q,S$。若数据已换到全机基准，不再乘一次 $\tau$。

### 1.2 纵向配平

忽略小角度投影与阻力偏距，或把这些力矩并入剩余项。后置尾翼近似：

$$C_L=C_{L_w}+\tau C_{L_h}$$

$$C_{m,cg}=C_{m,ac,w}+(h_g-h_w)C_{L_w}-\tau(h_h-h_g)C_{L_h}+C_{m,other}$$

$C_{m,other}$ 只含尚未计入的项，如推力线偏置、尾翼自身俯仰力矩。用 $qS\bar c$ 归一。若翼身数据已含机身，不再叠加独立机身力矩。$M_h=-q_h S_h C_{L_h}l_h$ 为有量纲尾载力矩。

配平同时满足 $C_L=C_{L,req}$ 和 $C_{m,cg}=0$。恒速水平直飞且无推力垂直分量时 $C_{L,req}=W/(qS)$。只有在已知剩余力矩且 $h_h\ne h_w$ 时，才可由上式反求

$$\tau C_{L_h}=\frac{C_{m,ac,w}+C_{m,other}+(h_g-h_w)C_{L,req}}{h_h-h_w}$$

检查翼身和尾翼各自的升力、配平舵偏和最大可达力矩，尤其在低动压、前重心、放襟翼、复飞和后重心恢复时。

### 1.3 静稳定裕度与中性点

在同一基准、固定舵面、动压和动力条件下，若总升力斜率 $C_{L_\alpha}>0$，局部纵向静稳定要求 $C_{m_\alpha}<0$。

$$SM=\frac{x_{np}-x_{cg}}{\bar c}=h_n-h_g=-\frac{C_{m_\alpha}}{C_{L_\alpha}},\qquad h_n=h_g-\frac{C_{m_\alpha}}{C_{L_\alpha}}$$

$SM$ 为小数，0.08 对应 8% MAC。中性点为导数中性的位置，实际后重心限制还取决于操纵、动态和失效状态。舵面自由、舵面固定和闭环增稳的导数应分别求取。

若需从部件求导，设 $a_w=dC_{L_w}/d\alpha$，$a_h=dC_{L_h}/d\alpha_h$，$\epsilon_\alpha=d\epsilon/d\alpha$。局部近似 $\tau$ 和气动中心不变，$m'_{res}$ 为 $C_{m,ac,w}+C_{m,other}$ 对迎角的导数：

$$B=\tau a_h(1-\epsilon_\alpha),\quad C_{L_\alpha}=a_w+B,\quad C_{m_\alpha}=(h_g-h_w)a_w-(h_h-h_g)B+m'_{res}$$

$$h_n=\frac{a_w h_w+B h_h-m'_{res}}{a_w+B}$$

若动压比随迎角显著变化或有推进耦合，直接对一致配平点附近的固定舵面全机数据求导。不要从一系列已重新配平且 $C_m=0$ 的点拟合静稳定导数。

## 2. 下洗、尾翼与配平阻力

- 后置平尾局部迎角 $\alpha_h=\alpha+i_h-\epsilon$，安装角需与机体基准一致。尾翼线性区可用 $C_{L_h}\simeq a_h(\alpha_h-\alpha_{0h})+a_{\delta}\delta_e$。
- 椭圆载荷的升力线处诱导角约 $C_{L_w}/(\pi A)$。理想远尾迹下洗约为其两倍，故远场初筛 $\epsilon_\alpha\simeq2a_w/(\pi A)$。实际平尾位置有限，随垂向错位、襟翼、尾流和滑流修正。不要混用近场角和远场导数。
- 尾翼遮蔽可能使 $\eta_h$ 降低，滑流也可能使其高于 1。深失速区不能靠附着流线性式确认尾翼效能。
- 正负尾载都可能出现。以相同总升力比较配平前后阻力，包含翼身升力重分配、尾翼和舵面增量，参见 [02 §7](02-aerodynamics.md)。

## 3. 操纵与配平求解

### 3.1 联立舵偏与迎角

已知基准 $(\alpha_0,\delta_{e0})$ 下的全机 $C_{L0},C_{m0}$，线性化求增量：

$$\begin{bmatrix}C_{L_\alpha}&C_{L_{\delta_e}}\\C_{m_\alpha}&C_{m_{\delta_e}}\end{bmatrix}
\begin{bmatrix}\Delta\alpha\\\Delta\delta_e\end{bmatrix}
=\begin{bmatrix}C_{L,req}-C_{L0}\\-C_{m0}\end{bmatrix}$$

当迎角确实固定且舵效非零时，力矩修正才可简化为 $\Delta\delta_e=-C_{m0}/C_{m_{\delta_e}}$。例：$C_{m0}=0.04$，$C_{m_{\delta_e}}=-0.8$ rad⁻¹，修正量为 +0.05 rad（约 +2.86°）。代回力矩为零，仍须核对升力。

矩阵接近奇异、舵效变号、舵偏或铰矩饱和、翼面局部失速时，报告控制余量或不可达状态。非线性问题迭代后检查残差，必要时连同推力求解。

### 3.2 舵面与执行系统

| 轴 | 常见控制 | 主要核对 |
|---|---|---|
| 俯仰 | 升降舵、全动平尾、鸭翼、升降副翼 | 抬轮、配平、拉平、失速恢复与推力变化 |
| 滚转 | 副翼、差动平尾、扰流板 | 滚转响应、反偏航、扭转反效和低速效能 |
| 偏航 | 方向舵、差动推力 | 侧风、失效不对称推力、偏航阻尼和剩余滚转能力 |

考虑偏角、速率、执行器功率、铰链力矩、故障后余量及联合指令饱和。V 尾或升降副翼的最大独立舵效通常不能同时使用。

## 4. 尾翼尺寸与航向稳定性

以 [03 §3](03-aero-layout.md) 的尾容积给初值。水平尾翼逐次改变面积和力臂，重复 §1–3 的导数与配平，取满足各工况要求的交集。提高尾容积也会影响惯量、阻力、结构和重心。

航向采用常用机体系（前、右、下），正侧滑对应右侧来流，正偏航力矩使机头向右。此处气动系数的机体轴区别于 §1 的几何站位。静航向恢复要求 $C_{n_\beta}>0$。记 $a_v$ 为垂尾侧力响应的正斜率幅值，$k_\beta=d\beta_v/d\beta$，$\eta_v=q_v/q$。后置单垂尾的一阶贡献：

$$C_{n_\beta}\simeq C_{n_\beta,other}+\eta_v a_v k_\beta\frac{S_v l_v}{S b}$$

若 $\eta_v a_v k_\beta l_v>0$，目标值与非垂尾贡献的正差乘 $Sb/(\eta_v a_v k_\beta l_v)$ 是仅按静稳定得到的初估面积。还需根据偏航力矩平衡检查侧风与单发失效，并考虑遮蔽和滚偏耦合。见 [航向稳定性与符号](https://aircraftflightmechanics.com/StaticStability/Directional.html)。

## 5. 动稳定性、操纵品质与增稳

- 在每个配平点建立线性模型，核对质量、惯量、重心、速度与坐标。无量纲角速度通常为 $pb/(2V),q_{pitch}\bar c/(2V),rb/(2V)$，与有量纲导数转换时保留尺度。[无量纲角速度](https://aircraftflightmechanics.com/StaticStability/Nondimensionalrates.html)
- 连续系统模态根 $\lambda=\sigma\pm i\omega_d$。振荡模态 $\omega_n=\sqrt{\sigma^2+\omega_d^2}$，$\zeta=-\sigma/\omega_n$，周期 $2\pi/|\omega_d|$。实根衰减时间常数 $-1/\sigma$ 仅对 $\sigma<0$ 有意义，发散实根可报倍增时间 $\ln2/\sigma$。
- 纵向辨认短周期与长周期，横航向辨认滚转衰减、螺旋和荷兰滚。按特征向量、时间尺度和响应辨识。纵向静稳定不保证全部动态稳定。
- SAS 提供稳定增稳，CAS 改善指令响应，电传是实现形式。放宽静稳定需核查增益调度、延迟、传感器、速率限制与降级模式。高迎角和失速恢复使用非线性模型或试验。
- 判定操纵品质需指定任务、飞行阶段和标准版本。美国运输类例见 [§25.173](https://www.law.cornell.edu/cfr/text/14/25.173) 与 [§25.181](https://www.law.cornell.edu/cfr/text/14/25.181)。导数符号和预设周期区间不足以证明合规。
