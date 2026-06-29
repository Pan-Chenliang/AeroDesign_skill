# Raymer 第六版全书知识路由

> 知识来源: Raymer, *Aircraft Design: A Conceptual Approach*, 6th Edition, AIAA, 2018。基于用户提供 PDF 的目录与全文抽取整理；本文件是章节路由和设计判断索引，不替代各专题文件。

---

## 1. 全书结构与对应知识库

| Raymer 章节 | 核心内容 | 本知识库入口 |
|---|---|---|
| Ch.1 Design - A Separate Discipline | 设计是几何、分析、需求和权衡的迭代活动 | `01-overall-design.md`, `12-design-workflow-checklists.md` |
| Ch.2 Overview of the Design Process | 需求、概念/初步/详细设计、IPD、CAD角色 | `01-overall-design.md`, `12-design-workflow-checklists.md` |
| Ch.3 Sizing from a Conceptual Sketch | 一阶起飞重量、任务燃油分数、湿面积展弦比、初始 trade | `01-overall-design.md`, `07-design-formulas.md` |
| Ch.4 Airfoil and Wing/Tail Geometry | 翼型、机翼几何、双翼、尾翼形式 | `02-aerodynamics.md`, `03-aero-layout.md` |
| Ch.5 T/W and W/S | 推重比、翼载、起降/爬升/转弯约束 | `01-overall-design.md`, `06-performance.md`, `10-weights-cost-optimization.md` |
| Ch.6 Initial Sizing | rubber/fixed engine sizing、几何与舵面初估 | `01-overall-design.md`, `12-design-workflow-checklists.md` |
| Ch.7 Configuration Layout and Loft | Dash-One layout、loft、湿面积、体积、CAD | `08-configuration-systems-integration.md` |
| Ch.8 Special Layout Considerations | 气动、结构、隐身、红外、噪声、脆弱性、可生产/维护性 | `03-aero-layout.md`, `08-configuration-systems-integration.md` |
| Ch.9 Crew, Passengers, Payload | 座舱、客舱、货舱、武器舱、炮装 | `08-configuration-systems-integration.md` |
| Ch.10 Propulsion and Fuel Integration | 动力选择、喷气/螺旋桨安装、燃油、绿色推进 | `09-propulsion-energy-integration.md` |
| Ch.11 Landing Gear and Subsystems | 起落架、轮胎、减震、收放、液压/电气/ECS | `08-configuration-systems-integration.md` |
| Ch.12 Aerodynamics | 气动力、升力、零升阻力、升致阻力、CFD | `02-aerodynamics.md`, `07-design-formulas.md` |
| Ch.13 Propulsion | 非安装/安装推力、部分功率、活塞/螺旋桨/涡桨 | `09-propulsion-energy-integration.md` |
| Ch.14 Structures and Loads | 载荷、材料、结构分析、有限元 | `04-structures.md` |
| Ch.15 Weights | 统计重量、部件重量、附加因素 | `04-structures.md`, `10-weights-cost-optimization.md` |
| Ch.16 Stability, Control, Handling | 静/动稳定、操纵、操稳品质 | `05-flight-control.md` |
| Ch.17 Performance and Flight Mechanics | 平飞、爬升、转弯、滑翔、能量机动、起降 | `06-performance.md` |
| Ch.18 Cost Analysis | LCC、RDT&E、生产、O&M、DOC/IOC、经济性 | `10-weights-cost-optimization.md` |
| Ch.19 Sizing and Trade Studies | 详细 sizing、优化矩阵、carpet plot、CAIV | `10-weights-cost-optimization.md` |
| Ch.20 Electric Aircraft | 电机、电池、燃料电池、混动、太阳能、BMF sizing | `09-propulsion-energy-integration.md`, `11-special-aircraft-concepts.md` |
| Ch.21 Vertical Flight | Jet VTOL、prop VTOL、直升机 | `11-special-aircraft-concepts.md` |
| Ch.22 Extremes of Flight | 火箭/发射、航天器、高超声速、飞艇 | `11-special-aircraft-concepts.md` |
| Ch.23 Unique Concepts | 飞翼/BWB、三角翼、前掠、鸭式推进、多机身、非对称、联翼、WIG、UAV、改型 | `11-special-aircraft-concepts.md` |
| Ch.24 Design Examples | 单座特技机、轻型超巡战斗机示例 | `12-design-workflow-checklists.md` |
| App. A-F | 单位、大气、空速、翼型、发动机曲线、需求规范 | `07-design-formulas.md`, `12-design-workflow-checklists.md` |

---

## 2. Raymer 全书级设计原则

1. **布局不是画图附属品**: 分析只会支持或推翻几何方案，真正被制造的是布局几何。概念设计 CAD 应服务于快速改型、测量和权衡，而不是过早做生产细节。
2. **先让东西装得下**: 机翼、机身、燃油、起落架、发动机、进气道、舱门、武器/货物、维护通道和结构传力路径必须同时检查。
3. **湿面积和翼展是亚声速效率的主导量**: 同翼展、同湿面积的飞机，即使外形差异很大，最大 L/D 也会接近。展弦比本身不是唯一指标。
4. **一阶 sizing 只给 ballpark**: 早期重量、阻力、推力和燃油估计必须在后续布局、气动、重量、性能和成本循环中反复校正。
5. **约束图找可行域，carpet plot 找优选点**: T/W-W/S 图先排除不满足起降、爬升、转弯、加速、升限等要求的区域，再按重量、成本或其他度量选择最优。
6. **不要迷信新构型**: 新概念常被湿面积、配平最大升力、重量增长、控制复杂度和包装困难抵消优势。必须用同等详细程度与常规构型比较。
7. **成本是最终设计度量之一**: 最小起飞重量不一定最小寿命周期成本；运输机和军用系统常需要 DOC/IOC、LCC、ROI、任务效能或 CAIV 驱动的权衡。
8. **电动飞机不能套用燃油重量分数**: 电池飞机在任务中重量近似不变，应使用 Battery Mass Fraction/可用电池质量分数，而不是燃油分数连乘。
9. **单位先于公式**: Raymer 传统飞机章节大量使用英制/美制单位，尤其是 lb、ft、slug、kt、n mile、hp、lb/hr/lb 和 lb/hr/bhp；电动飞机章节多用 SI/metric。计算前必须选定单位体系并显式换算。

---

## 3. 使用本知识库时的推荐检索顺序

- **从零开始设计**: `12` -> `01` -> `02/03/08/09` -> `10` -> `04/05/06` -> `07`
- **翼载/推重比/起飞重量**: `01` -> `06` -> `10` -> `07`
- **构型选择或三视图布局**: `03` -> `08` -> `02` -> `05`
- **发动机、进气道、螺旋桨、燃油**: `09` -> `03` -> `06`
- **电动/混动/VTOL/特殊飞行器**: `11` -> `09` -> `10` -> `06`
- **成本或商业可行性**: `10` -> `06` -> `12`
