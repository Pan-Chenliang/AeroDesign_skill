# 飞行性能与任务积分

Raymer 第六版 Ch.17。计算约定见 [07](07-design-formulas.md)。本文件用沿航迹的净推力 $T$、总阻力 $D$、真空速 $V$、当前重量 $W$ 和参考面积 $S$。除说明外取静风、局部平地、重力常量、推力沿速度方向。推力有明显法向分量时需重新列力平衡。

## 1. 力平衡与能量

非转弯的质点纵向方程，航迹角 $\gamma$ 向上为正：

$$m\dot V=T-D-W\sin\gamma,\qquad mV\dot\gamma=L-W\cos\gamma$$

$$E_s=h+\frac{V^2}{2g},\qquad P_s=\dot E_s=\frac{(T-D)V}{W}=\dot h+\frac{V\dot V}{g}$$

- 定速直线平飞 $L=W$，$T=D$。$w=W/S$，$q=\rho V^2/2$，$C_L=w/q$。抛物极曲线下 $D/W=qC_{D0}/w+Kw/q$。
- 定速直线爬升 $L=W\cos\gamma$，$T/W=\cos\gamma/(L/D)+\sin\gamma$，$ROC=\dot h=V\sin\gamma$。小角度才可令 $\cos\gamma\simeq1$。静风爬升梯度为 $\tan\gamma$，用百分数表示时乘 100。
- 转弯等 $L=nW$ 的工况用 $D/W=n C_D/C_L$（$C_L\ne0$）。加速消耗部分剩余功率。不得把 $P_s$ 一律当作爬升率。

## 2. 航程与续航

### 2.1 航段积分

- 用 [07 §3](07-design-formulas.md) 的质量型 TSFC 或 BSFC 换算出 $c_T$ 或 $c_P$。分段常值时喷气 $f=\exp[-t c_T/(L/D)]$，螺旋桨 $f=\exp[-R c_P/(\eta_p L/D)]$，其中 $f=W_{end}/W_{start}$。
- 保持高度和 TAS 不变时，燃油消耗使 $C_L$ 下降，$L/D$ 会变。长航段用分步积分或合适的解析模型，避免同时假设重量显著变化、密度和速度恒定、$C_L$ 也恒定。
- 每步按工况求发动机工作点，取 $\dot m_f=TSFC\cdot T$ 或 $BSFC\cdot P_{shaft}$，更新 $m_{j+1}=m_j-\dot m_f\Delta t$、高度和位置。怠速、地面、下降以流量图优先。将积分时间步长减半复算，报告航程或油量差。
- 飞行距离与地面航程分别积算。逆风减小地速，侧风需留出修正航向的速度分量。地速在航路方向非正时无法完成该航段。留空按时间，不将风速直接代入动压。
- 电池飞机按 [09 §5](09-propulsion-energy-integration.md) 积分功率，混动同时更新燃油质量和电量。备降、等待与最终储备按任务规定分开记录。

### 2.2 最优点取决于目标

设 $C_D=C_{D0}+KC_L^2$，同一构型、密度和重量。平飞时 $D=aV^2+b/V^2$，其中 $a=\rho S C_{D0}/2$，$b=2KW^2/(\rho S)$。这里的 $b$ 只是阻力多项式系数。

- 最小阻力满足 $aV^4=b$，即诱导项等于零升项。适用于恒定 TSFC 的喷气最长留空，或恒定 BSFC、桨效下的螺旋桨最大静风航程。
- 最小需用推进功率 $DV=aV^3+b/V$ 满足 $3aV^4=b$，诱导项为零升项的 3 倍。$C_L=\sqrt{3C_{D0}/K}$，速度约为最小阻力速度的 0.760 倍。适用于恒定桨效和 BSFC 的螺旋桨最大续航。
- 喷气定高最大瞬时航程指标为 $V(L/D)/c_T$。恒定 $c_T$ 时 $C_L=\sqrt{C_{D0}/(3K)}$。有风时改用航路地速，跨高度比较应考虑声速和发动机工作点。
- 真实选择须对照配平后 $C_{L,\max}$、抖振、失速裕度、桨效、动力图谱和运行限速。理论点落在包线外时报告限制条件和可行区内最优点。

资料：[Marchman 第 4 章](https://eng.libretexts.org/Bookshelves/Aerospace_Engineering/Aerodynamics_and_Aircraft_Performance_3e_%28Marchman%29/04%3A_Performance_in_Straight_and_Level_Flight)、[第 6 章](https://eng.libretexts.org/Bookshelves/Aerospace_Engineering/Aerodynamics_and_Aircraft_Performance_3e_%28Marchman%29/06%3A_Range_and_Endurance)。

## 3. 起飞与着陆

### 3.1 地面段

在平直跑道，地速 $V_g$ 向前为正，法向轮载 $N=W-L$。在轮子承载且忽略推力垂直分量时：

$$a_x=\frac{T_x-D-F_{wheel}}{m},\qquad s=\int_{V_{g,1}}^{V_{g,2}}\frac{V_g}{a_x(V_g)}\,dV_g$$

- 起飞 $F_{wheel}\simeq\mu_r N$。着陆需用实际制动力或受刹车轮载、制动能量和附着条件限制的等效值。反推按带符号的 $T_x$，扰流板改变 $L,D$。坡道另计沿坡重力，升力卸载已进入 $N$。
- $T_x,D,L$ 随空速、构型和动力变化，静推力需桨图或实测。气动计算用相对空气的速度，距离积分用地速。地效和风向必须说明。
- 恒加速度初筛 $s=(V_{g,2}^2-V_{g,1}^2)/(2a_x)$。例：地速 30 m/s 到 0，$a_x=-3$ m/s²，滑跑 150 m。制动减速度和温度上限需有依据。
- 若需继续加速而净力已降为零，或着陆无足够减速能力，不能用平均加速度掩盖。变号、非单调或带时延时用时间积分并检查状态转换。

### 3.2 距离边界

1. 起飞按松刹车至抬轮、抬轮至离地、离地过渡和爬至规定高度分段。若滑跑已算至离地，不再叠加一次从零加速至离地的距离。直线稳态爬升段静风水平距离为 $\Delta h/\tan\gamma$，只计过渡后剩余高度。
2. 着陆从规定高度至拉平开始，接拉平、接地及制动延迟、刹车至停止。直线下降段用 $\Delta h/|\tan\gamma|$。不得将同一高度损失在进近和拉平重复计入。
3. 分别标出实际重量、襟翼、推力设定、跑道坡度和表面、风、密度高度、离地或接地目标速度。没有这些输入时，只给所能确定的段或参数区间。襟翼变化还要更新力矩、尾翼余量和阻力。
4. 多发机另核对加速停止与临界发动机失效后继续起飞，平衡场长涉及决断速度和两种限制距离。计算的地面滑跑或过障距离不能直接作为批准场长。

参见 [Marchman 第 7 章](https://eng.libretexts.org/Bookshelves/Aerospace_Engineering/Aerodynamics_and_Aircraft_Performance_3e_%28Marchman%29/07%3A_Accelerated_Performance-_Takeoff_and_Landing)。美国运输类适用示例见 [14 CFR §25.113 起飞](https://www.law.cornell.edu/cfr/text/14/25.113) 与 [§25.125 着陆](https://www.law.cornell.edu/cfr/text/14/25.125)。干湿跑道、失效状态和参考高度按对应条款分别处理。

## 4. 爬升、下降与升限

- 固定高度、重量和构型，在允许速度范围逐点求定常爬升。最大爬升角对应的空速为 $V_X$，最大爬升率 $V\sin\gamma$ 对应的空速为 $V_Y$。小角度下分别比较剩余推力和剩余功率。二者没有通用固定速度比。
- 在各高度求最大可达爬升率，其降至零处为理论升限。实用升限应声明所用门槛和构型。例如 100 ft/min = 0.508 m/s，仅在任务选用此门槛时使用。
- 定速下降中 $\dot h<0$，下沉率取正数 $-\dot h=V(D-T)/W$。无推力静风滑翔时 $\tan|\gamma|=D/L$，最大航程对应最大 $L/D$。小下滑角下最小下沉近似对应最小需用功率。考虑风车阻力、重量和风。
- 单发失效（OEI）按剩余发动机实际可用安装推力求和，同时加入失效短舱、风车、配平和构型阻力，核对最小操纵速度。不要对已经扣除失效发动机的推力再次折减。
- 以美国双发运输类飞机为例，[14 CFR §25.121(b)–(d)](https://www.law.cornell.edu/cfr/text/14/25.121) 中收轮起飞、最后起飞及进近 OEI 对应的稳态梯度下限分别为 2.4%、1.2%、2.1%。三者的速度、重量、构型和额定推力条件不同。必须查明适用条款与修订版，区分实际与净航迹。不得套用于其他类别或全发复飞。

## 5. 水平协调转弯

取转弯角速度的大小，$n=L/W=1/\cos\phi>1$，无显著侧滑和推力法向分量。

$$R=\frac{V^2}{g\sqrt{n^2-1}},\qquad |\dot\psi|=\frac{g\sqrt{n^2-1}}{V},\qquad t_{turn}=\frac{2\pi N V}{g\sqrt{n^2-1}}$$

$N$ 为圈数，角速度为 rad/s。定速、定高、恒定过载才可直接用整圈时间。$n\to1$ 时转弯率趋零，半径趋于无穷。

- 瞬时过载上限取 $qS C_{L,\max}/W$、结构、配平、操纵和其他限制的最小值。若推力不足会损失速度或高度。
- 持续转弯还要满足 $T_{avail}\ge D=qS C_{D0}+K(nW)^2/(qS)$。给定速度下，推力给出的上限为 $n_T=\sqrt{(T_{avail}-qS C_{D0})qS/K}/W$。根号内为负或合并上限小于 1 时，该点连定高直飞也无法维持。等于 1 时没有定高持续转弯余量。
- 在整个可行速度区间分别找最小半径和最大转弯率。持续只指能量平衡，仍受燃料、电量、温度和额定时限约束。参见 [Marchman 第 8 章](https://eng.libretexts.org/Bookshelves/Aerospace_Engineering/Aerodynamics_and_Aircraft_Performance_3e_%28Marchman%29/08%3A_Accelerated_Performance-_Turns)。

## 6. 高速与包线验证

临界马赫数描述局部首次达到声速的工况，阻力发散马赫数依赖所用阻力增长判据。使用 $C_D(M,C_L,Re,\mathrm{config})$ 数据、安装推力图和进气限制联合求包线。不能由一个固定推重比判定超声速巡航能力。

常比热理想气体总温 $T_t=T_\infty[1+(\gamma_a-1)M^2/2]$，温度用 K，见 [NASA 等熵流关系](https://www.grc.nasa.gov/www/k-12/airplane/isentrop.html)。恢复温度、壁温还取决于边界层、时间、传热和辐射。不得由马赫数直接指定蒙皮温度。

交付性能图时注明重量、构型、空速类型、高度、大气、使用时限及边界来源，分别画出失速、抖振、动压、马赫数、推力或功率、结构和操纵限制。标出超出插值域和未验证的区域。
