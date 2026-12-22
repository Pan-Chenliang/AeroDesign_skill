# Raymer 第六版全书知识路由

> Daniel P. Raymer, *Aircraft Design: A Conceptual Approach*, 6th ed., AIAA Education Series, 2018, ISBN 978-1-62410-490-9。本页按主题指向知识库。下文含独立推导、教学算例与其他来源的补充，不能把每个数值都归为原书引文。

---

## 1. 全书结构与对应知识库

| Raymer 章节 | 核心内容 | 本知识库入口 |
|---|---|---|
| Ch.1 Design - A Separate Discipline | 设计是几何、分析、需求和权衡的迭代活动 | [01](01-overall-design.md), [12](12-design-workflow-checklists.md) |
| Ch.2 Overview of the Design Process | 需求、概念/初步/详细设计、IPD、CAD角色 | [01](01-overall-design.md), [12](12-design-workflow-checklists.md) |
| Ch.3 Sizing from a Conceptual Sketch | 一阶起飞重量、任务燃油分数、湿面积展弦比、初始 trade | [01](01-overall-design.md), [07](07-design-formulas.md) |
| Ch.4 Airfoil and Wing/Tail Geometry | 翼型、机翼几何、双翼、尾翼形式 | [02](02-aerodynamics.md), [03](03-aero-layout.md) |
| Ch.5 T/W and W/S | 推重比、翼载、起降/爬升/转弯约束 | [01](01-overall-design.md), [06](06-performance.md), [10](10-weights-cost-optimization.md) |
| Ch.6 Initial Sizing | rubber/fixed engine sizing、几何与舵面初估 | [01](01-overall-design.md), [12](12-design-workflow-checklists.md) |
| Ch.7 Configuration Layout and Loft | Dash-One layout、loft、湿面积、体积、CAD | [08](08-configuration-systems-integration.md) |
| Ch.8 Special Layout Considerations | 气动、结构、隐身、红外、噪声、脆弱性、可生产/维护性 | [03](03-aero-layout.md), [08](08-configuration-systems-integration.md) |
| Ch.9 Crew, Passengers, Payload | 座舱、客舱、货舱、武器舱、炮装 | [08](08-configuration-systems-integration.md) |
| Ch.10 Propulsion and Fuel Integration | 动力选择、喷气/螺旋桨安装、燃油、绿色推进 | [09](09-propulsion-energy-integration.md) |
| Ch.11 Landing Gear and Subsystems | 起落架、轮胎、减震、收放、液压/电气/ECS | [08](08-configuration-systems-integration.md) |
| Ch.12 Aerodynamics | 气动力、升力、零升阻力、升致阻力、CFD | [02](02-aerodynamics.md), [07](07-design-formulas.md) |
| Ch.13 Propulsion | 非安装/安装推力、部分功率、活塞/螺旋桨/涡桨 | [09](09-propulsion-energy-integration.md) |
| Ch.14 Structures and Loads | 载荷、材料、结构分析、有限元 | [04](04-structures.md) |
| Ch.15 Weights | 统计重量、部件重量、附加因素 | [04](04-structures.md), [10](10-weights-cost-optimization.md) |
| Ch.16 Stability, Control, Handling | 静/动稳定、操纵、操稳品质 | [05](05-flight-control.md) |
| Ch.17 Performance and Flight Mechanics | 平飞、爬升、转弯、滑翔、能量机动、起降 | [06](06-performance.md) |
| Ch.18 Cost Analysis | LCC、RDT&E、生产、O&M、DOC/IOC、经济性 | [10](10-weights-cost-optimization.md) |
| Ch.19 Sizing and Trade Studies | 详细 sizing、优化矩阵、carpet plot、CAIV | [10](10-weights-cost-optimization.md) |
| Ch.20 Electric Aircraft | 电机、电池、燃料电池、混动、太阳能、BMF sizing | [09](09-propulsion-energy-integration.md), [11](11-special-aircraft-concepts.md) |
| Ch.21 Vertical Flight | Jet VTOL、prop VTOL、直升机 | [11](11-special-aircraft-concepts.md) |
| Ch.22 Extremes of Flight | 火箭/发射、航天器、高超声速、飞艇 | [11](11-special-aircraft-concepts.md) |
| Ch.23 Unique Concepts | 飞翼/BWB、三角翼、前掠、鸭式推进、多机身、非对称、联翼、WIG、UAV、改型 | [11](11-special-aircraft-concepts.md) |
| Ch.24 Design Examples | 单座特技机、轻型超巡战斗机示例 | [12](12-design-workflow-checklists.md) |
| App. A-F | 单位、大气、空速、翼型、发动机曲线、需求规范 | [07](07-design-formulas.md), [12](12-design-workflow-checklists.md) |

---

## 2. 跨章节设计检查

1. **布局不是画图附属品**: 分析只会支持或推翻几何方案，真正被制造的是布局几何。概念设计 CAD 应服务于快速改型、测量和权衡，而不是过早做生产细节。
2. **先让东西装得下**: 机翼、机身、燃油、起落架、发动机、进气道、舱门、武器/货物、维护通道和结构传力路径必须同时检查。
3. **相似条件下比较翼展和湿面积**。等效摩擦和升致阻力效率相近时，湿面积展弦比可用于最大升阻比初筛。先核对马赫数、表面状态、配平与波阻，见 [01 §6](01-overall-design.md)。
4. **一阶 sizing 只给 ballpark**: 早期重量、阻力、推力和燃油估计必须在后续布局、气动、重量、性能和成本循环中反复校正。
5. **约束图找可行域，carpet plot 找优选点**: T/W-W/S 图先排除不满足起降、爬升、转弯、加速、升限等要求的区域，再按重量、成本或其他度量选择最优。
6. **不要迷信新构型**: 新概念常被湿面积、配平最大升力、重量增长、控制复杂度和包装困难抵消优势。必须用同等详细程度与常规构型比较。
7. **成本是最终设计度量之一**: 最小起飞重量不一定最小寿命周期成本；运输机和军用系统常需要 DOC/IOC、LCC、ROI、任务效能或 CAIV 驱动的权衡。
8. **区分能源类型**。纯电池任务近似恒质量，逐段累计能量并单独验证峰值功率、持续时长和热限制。燃料电池及燃油混动另有消耗质量和补能过程。
9. **单位先于公式**。先查表头和适用域，分清 lbm、lbf、slug、kt、nmi、机械马力及两类耗油率。以 [07](07-design-formulas.md) 的定义换算，不用章节或机型猜单位。

---

## 3. 从任务选择资料

- 完整方案从 [12 工作流](12-design-workflow-checklists.md) 开始，先定任务、重量口径和可比基准。
- 数值问题先看 [07 单位与公式](07-design-formulas.md)，再按上表查阅专题。配平、能源、起降等问题优先采用相应专题明确列出的条件。
- 历史统计值适合初筛。若来源、单位、拟合范围或原式有疑问，应注明缺失信息，回到原资料查表或改用有边界的物理推导。

## 4. 可核查的补充资料

| 用途 | 资料 |
|---|---|
| 计量、大气和速度 | [NIST SP 811 附录 B.8](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8)、[U.S. Standard Atmosphere 1976](https://ntrs.nasa.gov/citations/19770009539)、[FAA PHAK](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak) |
| 气动和载荷 | [NASA 诱导阻力](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/induced-drag-coefficient/)、[Schrenk 展向升力分布](https://ntrs.nasa.gov/citations/19930094469) |
| 性能和操稳 | [Marchman, Aerodynamics and Aircraft Performance](https://eng.libretexts.org/Bookshelves/Aerospace_Engineering/Aerodynamics_and_Aircraft_Performance_3e_%28Marchman%29)、[Smith, Longitudinal Stability](https://aircraftflightmechanics.com/StaticStability/LSS.html) |
| 能源 | [MIT 航程推导](https://ocw.mit.edu/courses/16-001-unified-engineering-materials-and-structures-fall-2021/mit16_001_f21_lec_driver_art.pdf#page=7)、[NASA X-57 电池评估](https://ntrs.nasa.gov/citations/20205005267) |
| 适用性 | [04 结构](04-structures.md)、[05 操稳](05-flight-control.md)、[06 性能](06-performance.md)、[08 系统](08-configuration-systems-integration.md) 中列出美国运输类示例。实际合规判断需核实项目适用的法规体系、版本和符合性方法 |
