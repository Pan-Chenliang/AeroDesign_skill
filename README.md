# AeroDesign Skill

AeroDesign is a skill for aircraft conceptual and preliminary design. It connects a design question to the relevant engineering notes, checks units and assumptions, and helps compare aircraft on a common mission.

AeroDesign 为飞机总体设计、气动布局、性能、稳定操纵和方案评审提供中文知识库，支持中英文提问。计算时区分已知条件、估算假设与待验证结论。

## Getting started

Use a checkout that contains [SKILL.md](SKILL.md). Place the whole repository in your tool's skills directory under the name `aero-design`. Keep `aero-knowledge/` and `scripts/` next to `SKILL.md`. For a manual session, ask the assistant to read `SKILL.md` from this checkout and follow its links.

In a client that supports explicit skill selection, invoke `$aero-design`. The knowledge base is readable without Python. The optional calculations and tests require Python 3.8+ and use only the standard library.

## Examples

- 用 `$aero-design` 比较展弦比从 5 增至 10 时，固定翼展和固定起飞重量及翼载两种方案的翼面积、弦长和诱导阻力。
- Review a four-seat electric aircraft for a 45-minute mission. Separate pack energy, continuous shaft power, peak power and reserves. Identify any missing inputs.
- 一架固定翼飞机的重量为 2,200 lbf，翼面积为 160 ft²。求 SI 翼载，并说明还需要什么数据才能估算失速速度。
- Compare conventional, V-tail and canard configurations for a Mach 0.78 business jet. Check trim and CG constraints at the same payload and range.

## Knowledge base

| Task | Notes |
|---|---|
| Plan a design or review | [Chapter map](aero-knowledge/00-raymer-6e-map.md), [Sizing](aero-knowledge/01-overall-design.md), [Workflow](aero-knowledge/12-design-workflow-checklists.md) |
| Develop the airframe | [Aerodynamics](aero-knowledge/02-aerodynamics.md), [Layout](aero-knowledge/03-aero-layout.md), [Structures](aero-knowledge/04-structures.md), [Systems](aero-knowledge/08-configuration-systems-integration.md) |
| Check flight conditions | [Stability and control](aero-knowledge/05-flight-control.md), [Performance](aero-knowledge/06-performance.md), [Units and formulas](aero-knowledge/07-design-formulas.md) |
| Compare concepts | [Propulsion and energy](aero-knowledge/09-propulsion-energy-integration.md), [Weights and cost](aero-knowledge/10-weights-cost-optimization.md), [Special concepts](aero-knowledge/11-special-aircraft-concepts.md) |

## Unit checks

AeroDesign distinguishes mass (`kg`, `lbm`, `slug`) from force (`N`, `lbf`), true airspeed from groundspeed, and mass-based fuel consumption from weight-based rates. Empirical coefficients retain their original units. Specify the meaning of an ambiguous `lb` before calculating.

Run these commands from the repository root to check conversions and run the regression suite.

```sh
python scripts/aero_calc.py 1 hp/lbm kW/kg
python scripts/aero_calc.py 120 lbf/ft2 N/m2
python -m unittest discover -s tests -v
```

The first two results should be about 1.644 kW/kg and 5,746 N/m². More examples and assumptions are in the [unit reference](aero-knowledge/07-design-formulas.md).

## Sources and scope

The notes summarize aircraft design methods and link to supporting sources, including Raymer's *Aircraft Design: A Conceptual Approach* (6th edition). The original textbooks and scanned PDFs are not distributed. For a correction, include the affected section, operating condition, units and a reproducible example or reference.

Use the skill for conceptual and preliminary estimates. Certification, manufacturing release and flight decisions require the applicable standards, aircraft-specific data and independent engineering verification.

## License

[MIT License](LICENSE)
