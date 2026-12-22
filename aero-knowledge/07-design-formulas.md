# 公式速查与单位核对

使用顺序：确认物理量和基准 → 按下表换算 → 在同一单位制内计算 → 检查量纲与数量级。Raymer 第六版附录 A–C 用于单位、大气和空速查阅。下列算例均为独立构造的回归检查。分段任务见 [01](01-overall-design.md)，性能条件见 [06](06-performance.md)，能源边界见 [09](09-propulsion-energy-integration.md)。

## 0. 单位先于公式

### 0.1 质量、力和单位制

- 质量 $m$ 和重量 $W=mg$ 分列。概念估算取标准重力 $g_0=9.80665$ m/s²，约 32.17405 ft/s²。SI 中用 kg、N、m、s。美制动力学可用 slug、lbf、ft、s。
- 原文写 `lb` 时先看定义、表头和量纲。重量和推力通常用 lbf，燃油质量流量常用 lbm/h。若输入有两种合理解释，先澄清或分别给结果。
- 在标准重力下，数值为 1 lbm 的质量重 1 lbf。以 lbm 和 ft/s² 直接做动力学时须用 $F=ma/g_c$，其中 $g_c\simeq32.17405$ lbm·ft/(lbf·s²)。已转换为 slug 后不再除以 $g_c$。
- 推重比 $T/W$ 无量纲。质量面密度 kg/m² 乘 $g$ 才是翼载 N/m²。压力与翼载量纲相同。
- 含拟合系数的公式先还原到原始单位和变量定义，特别注意 ft 与 in、kt 与 ft/s、对数底、百分数与小数、角度与弧度。不得只把输入改成 SI 而沿用有量纲的原系数。

### 0.2 换算表

按 [NIST SP 811 附录 B.8](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8) 的国际英尺和机械马力定义计算，表内数值取近似。

| 输入 | 等值 |
|---|---|
| 1 lbm / 1 lbf / 1 slug（分别） | 0.45359237 kg / 4.448221615 N / 14.593903 kg |
| 1 in，1 ft，1 ft²，1 ft³ | 0.0254 m，0.3048 m，0.09290304 m²，0.028316846592 m³ |
| 1 nmi，1 statute mile | 1852 m，1609.344 m |
| 1 kt | 1 nmi/h = 0.51444444 m/s = 1.68780986 ft/s |
| 1 lbf/ft²，1 psi | 47.880259 Pa，6894.757 Pa |
| 1 slug/ft³ | 515.37882 kg/m³ |
| 1 US gal，1 Imperial gal | 3.785411784 L，4.54609 L |
| 1 hp | 550 ft·lbf/s = 745.699872 W，区别于公制马力 PS |
| 1 hp/lbm（功率/质量） | 1.643986806 kW/kg |
| 1 hp/lbf（功率/重量） | 167.64 W/N |
| 1 Wh，1 kWh | 3600 J，3.6 MJ |
| 1 rad⁻¹ 的角导数 | $\pi/180$ 每度，反向换算乘 $180/\pi$ |

### 0.3 可复算的单位检查

从仓库根目录调用 [aero_calc.py](../scripts/aero_calc.py)。使用 `--help` 查看单位分组。程序只在同组换算，不会默认为质量乘重力。

```sh
python scripts/aero_calc.py 120 lbf/ft2 N/m2
python scripts/aero_calc.py 0.5 "lbm/(lbf*h)" "kg/(N*s)"
python scripts/aero_calc.py 0.45 "lbm/(hp*h)" g/kWh
```

依次约为 5745.63 N/m²、$1.41627\times10^{-5}$ kg/(N·s)、273.725 g/kWh。最后两项仍是质量口径。没有执行权限时按下述定义手算。

## 1. 大气、速度与动压

[U.S. Standard Atmosphere 1976](https://ntrs.nasa.gov/citations/19770009539) 的干空气低层近似。$H$ 是位势高度（m），$R_a=287.05287$ J/(kg·K)，$\gamma_a=1.4$。适用范围 0–20 km，不能把高度的英尺数直接代入。实测温压优先。

- $0\le H\le11000$：$T=288.15-0.0065H$ K，$p=101325(T/288.15)^{g_0/(0.0065R_a)}$ Pa。
- $11000<H\le20000$：$T=216.65$ K，$p=p_{11}\exp[-g_0(H-11000)/(R_a T)]$，$p_{11}\simeq22632.04$ Pa。
- $\rho=p/(R_aT)$，$a=\sqrt{\gamma_aR_aT}$，$M=V_{TAS}/a$，$q=\rho V_{TAS}^2/2=\rho_0 V_{EAS}^2/2$。海平面 $\rho_0\simeq1.225$ kg/m³，$a_0\simeq340.29$ m/s。11 km 时 $\rho\simeq0.36392$ kg/m³。
- IAS 经仪表和位置修正得 CAS，再作压缩性修正得 EAS。仅知 IAS 或 CAS 不应直接当 TAS。航路地速按真空速矢量加风矢量求解。跑道积分用地速，气动力用相对空气的速度。参考 [FAA PHAK 第 8、11 章](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak)。

## 2. 机翼与阻力

- $A=b^2/S$，$S=W_0/(W_0/S)$，$b=\sqrt{AS}$。仅固定翼载不能确定面积。面积固定时增大展弦比，翼展增大、平均几何弦 $S/b$ 减小。固定翼展则面积减小。
- 直边单梯形机翼 $S=b(c_r+c_t)/2$，$\lambda=c_t/c_r$，$\bar c=(2c_r/3)(1+\lambda+\lambda^2)/(1+\lambda)$。平均气动弦与平均几何弦一般不同。折线翼见 [03](03-aero-layout.md)。
- $L=qSC_L$，$D=qSC_D$，$Re=\rho Vc/\mu$。近似平飞 $C_L=(W/S)/q$。在已拟合范围内取 $C_D=C_{D0}+K C_L^2$，$K=1/(\pi A e)$。同一工况只计一次升致阻力。
- $V_s=\sqrt{2W/(\rho S C_{L,\max})}$ 为给定构型、重量、1g 的真空速估值。带襟翼的总值为基准值加增量，增量不能单独当总值。二维翼型到全机、升力线斜率、干扰和湿面积阻力见 [02](02-aerodynamics.md)。

## 3. 燃油耗率与航程

先分清输入是耗油质量率、重量率还是已折算的时间倒数。取正的耗油质量流量 $\dot m_f$，$W_i>0$ 为段首重量，$0<f=W_f/W_i\le1$ 为段末与段首重量比。这里下标 $f$ 表示 final。假设无风、准稳态平飞，各式中的效率和性能因子近似恒定。

### 3.1 喷气

质量型 $TSFC=\dot m_f/T$，SI 单位 kg/(N·s)。重量型 $c_T=g_0 TSFC$，单位 s⁻¹。若输入已是重量型 h⁻¹，只需除以 3600。标准重力下，输入 $x$ lbm/(lbf·h) 对应 $c_T=x/3600$ s⁻¹。不要再乘一次 9.81 或 32.17。

$$R=\frac{V}{c_T}\frac{L}{D}\ln(1/f),\qquad t=\frac{L/D}{c_T}\ln(1/f)$$

航程式取恒定 TAS 或短段代表值。定高定速时随燃油消耗 $C_L$ 下降，不保证 $L/D$ 恒定。若变化明显，按 [06 §2](06-performance.md) 分段积分。$V$ 用 m/s、$c_T$ 用 s⁻¹ 时得 m。若 $V$ 用 kt、$c_T$ 用 h⁻¹，则得 nmi。

例：180 m/s，$L/D=15$，$f=0.8$，TSFC 为 0.5 lbm/(lbf·h)，段航程约 4337.91 km。该耗油率取自 [Virginia Tech A4 第 22 页](https://www.aoe.vt.edu/content/dam/aoe_vt_edu/people/faculty/praj/avd-fundamentals/A4%20-%20Initial%20Sizing%20-%20Takeoff%20Weight%20Estimation.pdf#page=22) 的高涵道比涡扇巡航初值。同表等待初值为 0.4 lbm/(lbf·h)。实际计算优先用对应高度、马赫数和推力设定下的发动机数据。

### 3.2 螺旋桨

质量型 $BSFC=\dot m_f/P_{shaft}$，重量型 $c_P=g_0 BSFC$。用 kg/J 乘 m/s² 得 m⁻¹。输入 $y$ kg/kWh 时，$c_P=g_0y/(3.6\times10^6)$ m⁻¹。输入 $x$ lbm/(hp·h) 时，标准重力下 $c_P=x/(550\times3600)$ ft⁻¹，换成 m⁻¹ 再除以 0.3048。

$$R=\frac{\eta_p}{c_P}\frac{L}{D}\ln(1/f),\qquad f=\exp\left[-\frac{Rc_P}{\eta_p(L/D)}\right]$$

例：$\eta_p=0.8$，$L/D=12$，$f=0.8$，BSFC 为 0.45 lbm/(hp·h)，段航程约 2872.92 km。给定恒速时才直接用 $t=R/V$。变工况按 [06 §2](06-performance.md) 积分。

资料：[NASA 推力耗油率](https://www.grc.nasa.gov/www/k-12/airplane/sfc.html)、[MIT Breguet 推导](https://ocw.mit.edu/courses/16-001-unified-engineering-materials-and-structures-fall-2021/mit16_001_f21_lec_driver_art.pdf#page=7)、[Marchman 第 6 章](https://eng.libretexts.org/Bookshelves/Aerospace_Engineering/Aerodynamics_and_Aircraft_Performance_3e_%28Marchman%29/06%3A_Range_and_Endurance)。

## 4. 性能与约束速查

固定重量和密度，采用第 2 节极曲线。以下是数学最优点，需与失速裕度、最大动压、马赫数和可用推力范围求交。

| 目标 | 最优 $C_L$ | 速度相对最小阻力速度 $V_{md}$ |
|---|---|---|
| 最小阻力、最大升阻比 | $\sqrt{C_{D0}/K}$ | 1 |
| 最小需用推进功率 $DV$ | $\sqrt{3C_{D0}/K}$ | $3^{-1/4}\approx0.760$ |
| 喷气定高最大瞬时单位燃油航程，TSFC 固定 | $\sqrt{C_{D0}/(3K)}$ | $3^{1/4}\approx1.316$ |

$V_{md}=\sqrt{2W/(\rho S)}(K/C_{D0})^{1/4}$，$(L/D)_{\max}=1/(2\sqrt{K C_{D0}})$。

- 比剩余功率 $P_s=V(T-D)/W$，量纲 m/s。只有定速、无风梯度时才直接等于爬升率。
- 等效恒加速度时，滑跑 $s=(V_{g,2}^2-V_{g,1}^2)/(2a_x)$。起降全程、刹车和障碍物需另算，见 [06 §3](06-performance.md)。
- 水平协调转弯 $n=1/\cos\phi$，$|\dot\psi|=g\sqrt{n^2-1}/V$。转 $N$ 圈耗时 $2\pi NV/(g\sqrt{n^2-1})$，$n>1$。持续转弯还需满足推力约束。
- 用当前 $W/S$ 求 $D/W=qC_{D0}/(W/S)+Kn^2(W/S)/q$，按 [10 §4](10-weights-cost-optimization.md) 换回起飞基准。

## 5. 质量、力矩与能量

| 核对对象 | 关系与限制 |
|---|---|
| 空重与燃油 | 分数法 $W_0=(W_{crew}+W_{payload})/(1-f_e-f_{fuel})$ 需各项互斥，分母为正，分数与重量自洽。见 [01](01-overall-design.md) |
| 燃油 | 质量密度下 $V_f=m_f/\rho_f=W_f/(g\rho_f)$。再检查不可用量和膨胀空间，见 [08](08-configuration-systems-integration.md) |
| 结构 | 对半翼净线载积分求剪力和弯矩，区分均布与椭圆载荷，见 [04](04-structures.md) |
| 静裕度 | $SM=(x_{np}-x_{cg})/\bar c$，按向后为正，同一原点。0.05 即 5% MAC。配平与动压比见 [05](05-flight-control.md) |
| 电池 | $BMF=m_b/m_0$。轴端功率除以传动效率后加电池侧辅机功率，分段积分。可用窗口、功率和散热见 [09 §5](09-propulsion-energy-integration.md) |
| 悬停 | 用有效盘面积、空气密度和需用总推力求理想功率下界，见 [11 §3](11-special-aircraft-concepts.md) |

## 6. 可选计算函数

在仓库根目录使用 Python 3.8+。`isa` 使用位势米，`polar_speeds` 返回 TAS（m/s），`jet_range_m` 和 `prop_range_m` 接收质量型耗油率及其单位字符串。

`battery_mass_bounds` 的每段输入为（小时，轴功率 kW，电池至轴效率，电池侧辅助功率 kW，该段允许的包级比功率 kW/kg）。比功率未知填 `None`，此时只报告能量下界，功率及综合下界均标为未知。许用值需反映持续时间、SOC、温度及上一段的热影响。不能把长时负载拆成短段来套用峰值额定。

```python
from scripts.aero_calc import isa, polar_speeds, jet_range_m, prop_range_m, battery_mass_bounds

air = isa(11000)
print(air.density_kg_m3)
print(polar_speeds(12000, 16, 1.225, 0.025, 0.045))
print(jet_range_m(180, 15, 0.8, 0.5, "lbm/(lbf*h)"))
print(prop_range_m(0.8, 12, 0.8, 0.45, "lbm/(hp*h)"))
bounds = battery_mass_bounds([(0.5, 18, 0.9, 1, 0.30)], 250, 0.8)
print(bounds.energy_kg, bounds.power_kg, bounds.minimum_kg)  # 52.5 70.0 70.0
```
