# MLA01 Assignment 1: Intelligent Agent for an Emergency Hospital Environment

Python 3.10 or later, standard library only. Run from the repository root.

## What is done

| Task | What it covers | Code |
|---|---|---|
| 1 | Problem, PEAS, performance measure | Done |
| 2 | Environment type, uncertainty, trade-offs | Done |
| 3 | Four agent strategies compared | Done |
| 4 | Problem formulation and A* agent | Done |
| 5 | Five test cases and results | Done |

Not included: requests arriving mid-route, moving people and other robots, sensor delay in the simulation, and the close-range emergency stop.

## How to run

| Task | Command |
|---|---|
| 1. PEAS and rationality | `python Task1_PEAS_Specification/peas.py` |
| 2. Environment analysis | `python Task2_Environment_Analysis/environment.py` |
| 3. Strategy comparison | `python Task3_Strategy_Selection/strategies.py` |
| 4. Agent (module used by 3 and 5) | `Task4_Problem_Solving_Agent/agent.py` |
| 5. Scenario tests | `python Task5_Testing_Evaluation/tests.py` |

The hospital map, speeds, risk ratings, probabilities and score weights are illustrative assumptions.
`Task5_Testing_Evaluation/results.txt` holds the output of `tests.py`.

`Task4_Problem_Solving_Agent/analysis.py` prints the route table, A* steps and weight experiments used in Tasks 2 to 4.
