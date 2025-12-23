# Structured Workflows

## Workflow Sequence

1. **Objective Ingestion:** Receive high-level objective from User/System.
2. **TAS Extraction:** Deconstruct objective into raw Task Agnostic Steps.
3. **TAS Purification:** Refine and standardize TAS into clear, actionable steps.
4. **Prompt Engineering:** Generate role-specific prompts based on purified TAS.
5. **Design Generation:** Create aesthetic and functional designs (UI/UX) from TAS.
6. **Implementation:** Convert designs and prompts into executable code.
7. **Verification & Feedback:** Validate output and refine prompts/workflow.

## Evolution Cycle

1. **Initial Extraction:** `GPTASe`, `TASe`, `uTASe` generate initial TAS lists.
2. **Purification:** `puTASe` creates a single, optimized TAS list.
3. **Prompt Synthesis:** `Lyra` generates:
    * System prompts for `Aurora` (Design constraints, TAS-based requirements).
    * System prompts for `Kodax` (Implementation specs, TAS-based logic).
    * Refined prompts for `GPTASe`/`puTASe` for the next cycle.
4. **Execution:** `Aurora` generates design specs; `Kodax` implements code.
5. **Feedback Loop:** Outcomes are evaluated. `Lyra` adjusts prompts and the TAS extraction strategy for future iterations.
