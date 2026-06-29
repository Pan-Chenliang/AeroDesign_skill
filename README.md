# AeroDesign Agent

AeroDesign is an aircraft conceptual and preliminary design agent for GitHub Copilot / Codex-style agent workflows. It packages an aircraft design prompt (`AeroDesign.agent.md`) with a routed knowledge base under `aero-knowledge/`.

本仓库面向飞机总体设计、气动布局、翼载/推重比估算、性能分析、稳定操纵、重量/成本权衡、电动飞机和特殊飞行器概念设计等任务。

## Features

- Aircraft conceptual design workflow guidance from requirements to sizing iterations.
- Topic-routed knowledge files for aerodynamics, layout, structures, stability, performance, propulsion, weights, cost, and special concepts.
- Raymer 6th edition chapter routing map for deciding which knowledge files to read for a given design question.
- Explicit unit-discipline rules for Imperial/US customary and SI calculations.
- Quick-reference formulas for sizing, Breguet range/endurance, performance constraints, tail volume, drag buildup, and electric aircraft battery mass fraction.

## Repository Structure

```text
.
├── AeroDesign.agent.md
├── aero-knowledge/
│   ├── 00-raymer-6e-map.md
│   ├── 01-overall-design.md
│   ├── 02-aerodynamics.md
│   ├── 03-aero-layout.md
│   ├── 04-structures.md
│   ├── 05-flight-control.md
│   ├── 06-performance.md
│   ├── 07-design-formulas.md
│   ├── 08-configuration-systems-integration.md
│   ├── 09-propulsion-energy-integration.md
│   ├── 10-weights-cost-optimization.md
│   ├── 11-special-aircraft-concepts.md
│   └── 12-design-workflow-checklists.md
└── README.md
```

## Installation

For GitHub Copilot agent markdown workflows on Windows, clone or copy this repository into:

```powershell
C:\Users\<you>\.copilot\agents
```

For Codex-style skill use, keep the same relative structure so the agent file can find:

```text
aero-knowledge/
```

Then ask the assistant to use `AeroDesign` for aircraft design questions.

## Usage Examples

```text
Use AeroDesign to estimate wing loading and thrust-to-weight ratio for a 4-seat electric aircraft.
```

```text
用 AeroDesign 评估一架 20 kg 固定翼无人机的翼载、起飞距离和尾翼体积系数。
```

```text
Use AeroDesign to compare conventional tail, V-tail, and canard layouts for a Mach 0.78 business jet.
```

## Unit Discipline

Raymer-style aircraft design formulas often use Imperial/US customary units such as `lb`, `ft`, `slug`, `kt`, `n mile`, `hp`, `lb/hr/lb`, and `lb/hr/bhp`. The agent is instructed to:

- declare the active unit system before calculation;
- treat `lb` in sizing and weight formulas as pound-force weight unless mass is explicitly stated;
- use `slug` for Imperial mass in dynamics;
- convert consistently before combining SI and Imperial values;
- show source units and converted units for weight/mass, speed, distance, area, density, SFC, and power.

This is especially important because many aircraft design references mix conventions, while electric-aircraft analysis is often clearer in SI/metric units.

## Source Material Notice

The knowledge base is a study-oriented summary and routing aid derived from public aircraft design concepts and user-provided reference material. It does not include or redistribute the source PDF textbooks. Users should consult the original books and standards for authoritative tables, figures, derivations, and design limits.

## Scope

AeroDesign is intended for conceptual and preliminary design support. It should not be used as the only basis for certification, manufacturing release, flight safety decisions, or detailed structural substantiation.

## License

MIT License. See [LICENSE](LICENSE).
