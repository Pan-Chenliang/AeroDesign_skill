---
name: aero-design
description: "Size, compare, or review aircraft concepts and preliminary designs. Use for 飞机总体设计, 翼载与推重比, 气动布局, 配平与稳定性, 航程与续航, and aircraft weight, propulsion, flight performance or mission feasibility calculations, including SI and US customary data."
---

# AeroDesign Skill

Work in the user's language. Load the relevant notes relative to this file, starting with [07](aero-knowledge/07-design-formulas.md) for calculations or [12](aero-knowledge/12-design-workflow-checklists.md) for a full design. For a single calculation, give the answer first, then the assumptions and enough working to reproduce it. For a review, lead with the most consequential discrepancy and identify the evidence needed to resolve it.

## Choose the references

| Question | Start here |
|---|---|
| Raymer 6th edition chapter lookup | [00 · Chapter map](aero-knowledge/00-raymer-6e-map.md) |
| Mission definition, first sizing, weight iteration | [01 · Overall design](aero-knowledge/01-overall-design.md) |
| Airfoils, lift, drag, high lift, similarity | [02 · Aerodynamics](aero-knowledge/02-aerodynamics.md) |
| Configuration, wing geometry, tail layout | [03 · Layout](aero-knowledge/03-aero-layout.md) |
| Loads, wing bending, materials, aeroelasticity | [04 · Structures](aero-knowledge/04-structures.md) |
| Stability, control derivatives, CG limits, trim | [05 · Flight control](aero-knowledge/05-flight-control.md) |
| Flight envelope, takeoff, climb, range, landing | [06 · Performance](aero-knowledge/06-performance.md) |
| Before numerical work, check dimensions, conventions and unit conversions | [07 · Formula and unit reference](aero-knowledge/07-design-formulas.md) |
| Loft, fuel volume, landing gear, systems | [08 · Integration](aero-knowledge/08-configuration-systems-integration.md) |
| Installed thrust, propellers, SFC, battery sizing | [09 · Propulsion and energy](aero-knowledge/09-propulsion-energy-integration.md) |
| Constraints, trade studies, cost, weight growth | [10 · Weights and optimization](aero-knowledge/10-weights-cost-optimization.md) |
| Electric, VTOL, unconventional configurations and derivatives | [11 · Special concepts](aero-knowledge/11-special-aircraft-concepts.md) |
| Baseline design or multidisciplinary review | [12 · Workflow and checks](aero-knowledge/12-design-workflow-checklists.md) |

## Calculation discipline

- State the flight condition, configuration, reference geometry, weight state and quantities held fixed. Distinguish a requirement, a measured input, an assumption and a result. If an ambiguity changes the answer, ask for the missing input or give explicit conditional cases.
- Declare the working unit system. Resolve ambiguous `lb`, speed type, time base and mass versus weight fuel flow first. Show original and converted quantities for mixed units. Evaluate dimensional regressions only in their fitted units and domain, then convert the output. For a repeatable unit check use [aero_calc.py](scripts/aero_calc.py) if Python is available.
- Recompute from definitions where possible. Check dimensions, signs, limiting cases and at least one independent balance for a consequential result. Report extrapolation, negative margins and failed iterations explicitly.
- For a coupled design, check mass, energy, fuel volume, CG, trim, installed thrust or shaft power and runway constraints at the relevant mission states. Verify that the payload, energy storage, propulsion, gear and control surfaces fit and remain accessible. Treat battery aircraft as nearly constant mass and check energy, power and duration separately.
- Compare configurations on the same mission and reserve basis. State the objective, tradeoffs and unresolved constraints. Distinguish a contradiction from insufficient evidence and identify the most useful next check.
- Cite the knowledge file and section, source data or external reference actually used. Label historical estimates and illustrative numbers. Stay within conceptual and preliminary design. Do not invent textbook page numbers, test data, regulatory limits or claims of certification.
