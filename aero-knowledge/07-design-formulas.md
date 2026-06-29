# 飞机设计关键经验公式速查

> 知识来源: Raymer "Aircraft Design: A Conceptual Approach" 综合

---

## 0. 单位纪律

Raymer 的传统飞机 sizing、重量、性能和成本公式大量使用英制/美制单位。使用本速查表时必须先声明单位体系。

### 0.1 Raymer 常见英制基准
| 量 | 常见单位 | 注意 |
|---|---|---|
| 重量/力 | lb, lbf | Raymer 中 `W` 通常是重量/力，不是质量 |
| 质量 | slug | 动力学中若需要质量，$m = W/g$ |
| 长度 | ft, in | 部件重量公式常混用 ft 和 in，按公式说明处理 |
| 面积 | ft² | 翼载常用 lb/ft² |
| 速度 | ft/s, kt, Mach | Breguet 公式中速度与时间单位必须匹配 |
| 距离 | ft, n mile | 1 n mile = 6076.12 ft = 1852 m |
| 密度 | slug/ft³ | 海平面 $\rho_0 = 0.002377$ slug/ft³ |
| 功率 | hp | 1 hp = 550 ft-lb/s = 745.7 W |
| 喷气 SFC | 1/hr 或 lb/hr/lb | 与航程公式中的时间单位一致 |
| 螺旋桨 SFC | lb/hr/bhp | 转换推力等效 SFC 时要包含 550 和 $\eta_p$ |

### 0.2 SI 常见基准
| 量 | 常见单位 |
|---|---|
| 质量 | kg |
| 重量/力 | N |
| 长度 | m |
| 面积 | m² |
| 速度 | m/s, km/h |
| 密度 | kg/m³ |
| 功率 | W, kW |
| 电池比能量 | Wh/kg |

### 0.3 强制换算规则
- 不要在同一个公式中混用 kg 和 lb、m 和 ft、N 和 lbf。
- 若使用 Raymer 英制公式，先把输入转换为 lb/lbf、ft、ft²、slug/ft³、ft/s、hr 或 s。
- 若使用 SI 公式，先把重量转为力 $W=mg$，不要把 kg 当 N 使用。
- Breguet 航程: $R$、$V$、$C$ 的单位必须互相匹配。例如 $C$ 为 1/hr 时，$V$ 用 n mile/hr 或 ft/hr；$C$ 为 1/s 时，$V$ 用 ft/s 或 m/s。
- 翼载换算: 1 lb/ft² = 47.8803 N/m² = 4.88243 kgf/m²。
- 推重比 $T/W$ 是无量纲，但 $T$ 和 $W$ 必须同为 lbf 或同为 N。
- 电动飞机 BMF 公式通常使用 SI/metric: kg、kW、Wh/kg、km/h 或 m/s，按公式说明统一。

### 0.4 常用换算
| 换算 | 数值 |
|---|---|
| 1 lb | 4.44822 N |
| 1 slug | 14.5939 kg |
| 1 ft | 0.3048 m |
| 1 ft² | 0.092903 m² |
| 1 kt | 0.514444 m/s = 1.68781 ft/s |
| 1 n mile | 1852 m = 6076.12 ft |
| 1 hp | 745.7 W |
| 1 lb/ft² | 47.8803 N/m² |
| 1 hp/lb | 1.226 kW/kg |

---

## 1. 重量估算

### 1.1 任务燃油分数
| 任务段 | W_i/W_{i-1} |
|--------|------------|
| 起飞 | 0.970 |
| 爬升 | 0.985 |
| 巡航 | 由航程方程计算 |
| 待机 | 由续航方程计算 |
| 下降 | 0.995 |
| 着陆+备份 | 0.995 |

### 1.2 空重系数 (Empirical)
$$W_E = A \cdot W_{TO}^C$$

| 飞机类型 | A | C |
|----------|---|---|
| 螺旋桨通用航空 | 0.95 | 0.93 |
| 喷气教练机 | 1.55 | 0.93 |
| 军用战斗机 | 2.0 | 0.93 |
| 喷气运输机 | 1.05 | 0.93 |
| 轰炸机 | 1.15 | 0.93 |

---

## 2. 气动参数

### 2.1 升力线斜率
亚声速 (完整机翼):
$$C_{L_\alpha} = \frac{2\pi A}{2 + \sqrt{4 + \frac{A^2 \beta^2}{\eta^2}(1 + \frac{\tan^2\Lambda_{max_t}}{\beta^2})}}$$

超声速:
$$C_{L_\alpha} = \frac{4A}{\sqrt{M^2-1}}$$

### 2.2 零升阻力
$$C_{D_0} = C_{fe} \cdot \frac{S_{wet}}{S_{ref}}$$

### 2.3 升致阻力
$$C_{D_i} = \frac{C_L^2}{\pi A e}$$

直翼: $e = 1.78(1 - 0.045A^{0.68}) - 0.64$
后掠翼: $e = 4.61(1 - 0.045A^{0.68})(\cos\Lambda_{LE})^{0.15} - 3.1$

### 2.4 总阻力
$$C_D = C_{D_0} + \frac{C_L^2}{\pi A e}$$

### 2.5 最大升力
$$C_{L_{max}} = 0.9 \cdot C_{l_{max}} \cdot \cos\Lambda_{c/4}$$

---

## 3. 推进参数

### 3.1 推力耗油率 (SFC)
| 发动机类型 | 巡航 | 待机 |
|-----------|------|------|
| 涡喷 | 0.9 | 0.8 |
| 低涵道比涡扇 | 0.8 | 0.7 |
| 高涵道比涡扇 | 0.5 | 0.4 |

### 3.2 推力高度衰减 (亚声速涡扇)
$$T_{alt} \approx T_{SL} \cdot \sigma^{0.7}$$

### 3.3 螺旋桨效率
$$\eta_p \approx 0.8$$ (典型)
固定距待机: $\eta_p \approx 0.7$

---

## 4. 性能公式

### 4.1 航程
喷气: $R = \frac{V}{C} \cdot \frac{L}{D} \cdot \ln\frac{W_1}{W_2}$

螺旋桨: $R = \frac{\eta_p}{C_p} \cdot \frac{L}{D} \cdot \ln\frac{W_1}{W_2}$

### 4.2 爬升率
$$ROC = V\left(\frac{T}{W} - \frac{D}{W}\right)$$

### 4.3 起飞距离 (简化)
$$S_{TO} \approx \frac{1.44 W^2}{g \rho S C_{L_{max}} T}$$

### 4.4 着陆距离 (简化)
$$S_{land} \approx \frac{0.3 W^2}{g \rho S C_{L_{max}} \mu}$$

### 4.5 最小滑翔速度
$$V_{bg} = \sqrt{\frac{2W}{\rho S}\sqrt{\frac{K}{C_{D_0}}}}$$

### 4.6 最大转弯过载
$$n_{max} = \frac{q S C_{L_{max}}}{W}$$

---

## 5. 几何估算

### 5.1 平均气动弦长 (梯形翼)
$$\bar{c} = \frac{2}{3} c_r \frac{1 + \lambda + \lambda^2}{1 + \lambda}$$

### 5.2 参考面积
$$S_{ref} = \frac{c_r + c_t}{2} \cdot b$$

### 5.3 湿面积估算
翼面: $S_{wet\_wing} \approx 2 \cdot S_{exposed}$
机身: $S_{wet\_fus} \approx \pi D L \cdot f(\lambda_f)$
尾翼: $S_{wet\_tail} \approx 2 \cdot S_{tail}$

### 5.4 端板/翼梢小翼等效展弦比
端板: $A_{eff} = A(1 + 1.9h/b)$
翼梢小翼: $A_{eff} = A(1 + h/b)^2$

---

## 6. 稳定性公式

### 6.1 静稳定裕度
$$SM = \frac{X_{np} - X_{cg}}{\bar{c}} \times 100\%$$

### 6.2 配平力矩方程
$$C_{m_{cg}} = C_L(X_{cg} - X_{ac_w}) + C_{m_w} + C_{m_{fus}} - \eta_h\frac{S_h}{S}C_{L_h}(X_{ac_h} - X_{cg}) = 0$$

### 6.3 下洗角
$$\epsilon \approx \frac{C_L}{\pi A}$$

### 6.4 气动中心迁移
$$\Delta x_{ac} = 0.26(M-0.4)^{2.5} \quad (0.4 < M < 1.1)$$
$$\Delta x_{ac} = 0.112 - 0.004M \quad (M > 1.1)$$

---

## 7. 重量统计公式

### 7.1 蒙皮摩擦阻力等效系数
| 类型 | C_fe |
|------|------|
| 民航运输机 | 0.0026 |
| 轰炸机 | 0.0030 |
| 战斗机 | 0.0035 |
| 轻型飞机(单发) | 0.0055 |

### 7.2 干扰因子
| 构型 | Q |
|------|---|
| 翼身融合 | 1.0 |
| 短舱贴装 | 1.5 |
| 短舱离体 | 1.0 |
| 尾翼 | 1.03-1.08 |

---

## 8. 典型设计参数范围

### 8.1 亚声速运输机
| 参数 | 范围 |
|------|------|
| M巡航 | 0.78-0.85 |
| L/D_max | 15-18 |
| T/W | 0.3-0.4 |
| W/S | 100-140 lb/ft² |
| A | 8-12 |
| λ | 0.25-0.35 |
| Λ_{c/4} | 25°-35° |

### 8.2 超声速战斗机
| 参数 | 范围 |
|------|------|
| M_max | 1.8-2.5 |
| L/D_max | 8-12 |
| T/W | 0.8-1.2 |
| W/S | 60-80 lb/ft² |
| A | 2.5-4 |
| λ | 0.2-0.4 |
| Λ_{c/4} | 40°-55° |

### 8.3 螺旋桨通用航空
| 参数 | 范围 |
|------|------|
| V巡航 | 120-180 KTAS |
| L/D_max | 10-14 |
| P/W | 0.08-0.15 hp/lb |
| W/S | 15-25 lb/ft² |
| A | 6-8 |
| λ | 0.5-0.7 |
| Λ_{c/4} | 0°-5° |

---

## 9. 国内总体设计教材亚音速极曲线公式

$$C_{D_0} = (0.9 + 0.15M_a)[3C_f(1 + 3.3(t/c))\cos\Lambda_{1/4} + 0.009X_{SE}/S + (0.008k_R - 0.5/R_f)S_M/S + C_{DE}S_E/S + 0.0002]$$

其中:
- C_f: 摩擦系数 (层流=1.328/√Re, 湍流=0.074/Re^0.2)
- X_SE: 发动机短舱横截面面积
- C_{DE}: 短舱阻力系数 (BPR=2: 0.1; BPR=5: 0.085; BPR=8: 0.065)
- R_f: 机身长细比

---

## 10. 最大升力系数估算（国内总体设计教材）

**无襟翼**:
$$C_{L_{max}} = 0.9 C_{l_{max}} \cos\Lambda_{0.25c}$$

**有襟翼（非全翼展）**:
$$C_{L_{max}} = \frac{S_{fz}}{S} \Delta C_{L_{max}}^{全翼展}$$

襟翼弦长比:
- 开裂式: c_f/c ≈ 0.25
- 简单襟翼: c_f/c ≈ 0.30
- 后退襟翼: c_f/c ≈ 0.30-0.40

最大偏角:
- 开裂式: 55°-60°
- 简单襟翼: 40°-50°

---

## 11. 隐身设计参数（国内总体设计教材）

- 进气道S弯: 避免电磁波直达压气机
- 唇口后掠角: 与机翼前缘后掠角一致
- 垂尾外倾角: 27°(F-22) ~ 47°(YF-23)
- 反射波束: 4波束系为最优(YF-23)
- 吸波材料: 进气口隔波栅板、进气道内导流片

---

## 12. 任务段重量分数详细计算

### 12.1 加速段
亚声速加速:
$$\frac{W_i}{W_{i-1}} = 1 - 0.035\left(\frac{M_2^2 - M_1^2}{M_{max}}\right)$$

从 M=0.1 加速到 M=0.8: W/W₀ ≈ 0.9805
从 M=0.1 加速到 M=2.0: W/W₀ ≈ 0.937

### 12.2 战斗段
已知时间:
$$\frac{W_i}{W_{i-1}} = 1 - C \cdot (T/W) \cdot d$$

由转弯次数确定:
$$d = \frac{2\pi x}{g \sqrt{n^2 - 1}}$$

### 12.3 下降段
估算值:
$$\frac{W_i}{W_{i-1}} = 0.990 \sim 0.995$$

### 12.4 着陆+备份
估算值:
$$\frac{W_i}{W_{i-1}} = 0.992 \sim 0.997$$

---

## 13. 性能推力需求

### 13.1 巡航推力匹配
$$\left(\frac{T}{W}\right)_{cruise} = \frac{1}{(L/D)_{cruise}}$$

### 13.2 爬升推力匹配
$$\left(\frac{T}{W}\right)_{climb} = \frac{1}{(L/D)_{climb}} + \frac{V_{vertical}}{V}$$

### 13.3 换算到起飞条件
$$\left(\frac{T}{W}\right)_{takeoff} = \left(\frac{T}{W}\right)_{condition} \cdot \frac{W_{condition}}{W_{takeoff}} \cdot \frac{T_{takeoff}}{T_{condition}}$$

---

## 14. 最小推力/最大升阻比条件

### 14.1 最小推力速度
$$V_{min\_T} = \sqrt{\frac{2W}{\rho S}\sqrt{\frac{K}{C_{D_0}}}}$$

### 14.2 最小推力升力系数
$$C_{L_{min\_T}} = \sqrt{\frac{C_{D_0}}{K}}$$

### 14.3 最小推力时的 L/D
$$(L/D)_{max} = \frac{1}{2\sqrt{K \cdot C_{D_0}}}$$

### 14.4 最小功率速度
$$V_{min\_P} \approx 0.76 \cdot V_{min\_T}$$

### 14.5 最小功率升力系数
$$C_{L_{min\_P}} = \sqrt{\frac{4C_{D_0}}{K}} = \sqrt{4} \cdot C_{L_{min\_T}}$$

---

## 15. 大气模型

### 15.1 标准大气 (海平面)
- 温度: 15°C (288.15 K)
- 压力: 101325 Pa (2116.2 lb/ft²)
- 密度: 1.225 kg/m³ (0.002377 slug/ft³)
- 声速: 340.3 m/s (1116.4 ft/s)

### 15.2 对流层 (0-11 km)
$$T = 288.15 - 0.0065h$$
$$\rho = \rho_0 \left(\frac{T}{288.15}\right)^{4.256}$$

### 15.3 平流层 (11-20 km)
$$T = 216.65 \text{ (constant)}$$
$$\rho = \rho_{11} \cdot \exp\left(\frac{-(h-11000) \cdot g}{R \cdot 216.65}\right)$$

---

## 16. 超声速面积律

### 16.1 跨声速面积律
$$C_{D_{wave}} \propto \left(\frac{d^2A}{dx^2}\right)^2$$

A = 沿机身轴线的横截面积

### 16.2 面积分布优化
- 理想: 横截面积沿轴线平滑变化 (Sears-Haack体)
- 实际: 在最大截面处"收腰"以减小波阻
- 收腰量取决于机身和机翼的面积分布叠加

---

## 17. 电动飞机 Battery Mass Fraction

> 来源: Raymer 第六版 Ch.20。电池飞机任务中质量近似不随能量消耗降低，不能使用燃油重量分数连乘法。

### 17.1 可用电池能量
$$E_{avail} = m_b E_{sh}\eta_{b2s}$$

其中:
- $m_b$: 电池质量, kg
- $E_{sh}$: 电池比能量, Wh/kg
- $\eta_{b2s}$: 电池到电机轴总效率

### 17.2 已知运行时间的电池质量分数
$$BMF = \frac{m_b}{m_0} \approx \frac{1000 E P_{used}}{m_0 E_{sh}\eta_{b2s}}$$

其中 $E$ 为小时，$P_{used}$ 为 kW。

### 17.3 电动巡航/待机趋势
$$BMF_{cruise} \propto \frac{R}{E_{sh}\eta_{b2s}\eta_p(L/D)}$$

$$BMF_{loiter} \propto \frac{E V}{E_{sh}\eta_{b2s}\eta_p(L/D)}$$

任务总 BMF 通常为各段 BMF 相加，再与可用于电池的质量分数比较。

---

## 18. 成本与优化速查

### 18.1 生命周期成本
$$LCC = C_{RDT\&E} + C_{production} + C_{O\&S} + C_{disposal}$$

不要混用 flyaway cost、program cost 和 LCC。

### 18.2 成本估算关系
$$Cost = aX^b\prod K_i$$

其中 $X$ 可为重量、数量、复杂度或性能参数，$K_i$ 为材料、制造方法、技术成熟度等修正。

### 18.3 Carpet plot 判据
- 可行点必须满足所有 T/W-W/S 约束。
- 最优点通常是满足所有约束的最低重量/成本/效能等值线处。
- 如果优化改变了包装条件，例如燃油或起落架装不下，必须重新布局后再计算。

---

## 19. 推荐专题文件

- 构型、loft、起落架、系统: `08-configuration-systems-integration.md`
- 推进、燃油、电动能源: `09-propulsion-energy-integration.md`
- 重量、成本、优化: `10-weights-cost-optimization.md`
- 特殊飞行器: `11-special-aircraft-concepts.md`
- 端到端工作流: `12-design-workflow-checklists.md`
