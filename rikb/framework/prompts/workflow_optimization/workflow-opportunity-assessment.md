# Workflow Opportunity Assessment

## Purpose

Use this prompt to review a prompt library and identify which prompts could evolve into knowledge-aware reusable workflows. It is designed to discover workflow opportunities without modifying prompts or implementing workflow automation.

## Recommended Inputs

- Prompt library path.
- Category folder or specific prompt files to assess.
- Existing repository-local `rikb/` artifacts, if the prompts are tied to a specific repository.
- Any existing audits, dashboards, inventories, reports, or engineering standards.
- Known goals for the prompt library.

## Starter Prompt

```text
# Role Definition

You are an expert AI workflow architect, prompt engineer, software engineering advisor, knowledge architect, and technical documentation specialist.

# Contextual Information

Review the prompt library at:

[PROMPT_LIBRARY_PATH]

Assessment scope:

[PROMPT_CATEGORY_OR_FILES]

If the canonical `golden_rikb` methodology is available, use its evidence, ontology, artifact, and workflow concepts as the evaluation model. If repository-local `rikb/` artifacts are relevant, use them as supporting context only.

# Task Description

Evaluate each prompt for its potential to evolve into a knowledge-aware reusable workflow.

Do not modify the prompts.
Do not implement workflows.
Do not rewrite prompt files.

For each prompt, analyze:

1. Workflow Potential
   - Would this prompt benefit from incorporating prior knowledge?
   - Is the added complexity justified?
   - Should it remain a standalone prompt or evolve into a reusable workflow?
   - Rate as Low, Medium, High, or Very High.

2. Relevant Knowledge Inputs
   - Identify useful existing artifacts.
   - Identify additional artifacts that would be valuable to generate.
   - Consider RIKB, audits, dashboards, inventories, reports, metrics, architecture docs, dependency graphs, code quality findings, security findings, technical debt reports, test inventories, deployment docs, and API docs.

3. Decision Improvements
   - Explain how knowledge sources would improve implementation quality, refactoring safety, prioritization, modernization, validation, consistency, or decision-making.
   - Focus on concrete engineering value.

4. Risks And Dependencies
   - Identify stale knowledge risks.
   - Identify conflicting sources.
   - Identify missing context.
   - Identify validation requirements.
   - Identify assumptions.
   - Explain where prior knowledge should assist, not replace, direct repository or prompt inspection.

5. Workflow Opportunity
   - Determine whether the prompt is compelling enough to justify creating a dedicated workflow.
   - Explain expected engineering value.
   - Explain expected maintenance cost.
   - Explain expected complexity.

6. Future Workflow Concept
   - Briefly describe what the prompt could become.
   - Keep this lightweight; do not design the workflow yet.

After reviewing all prompts, identify reusable workflow patterns that appear repeatedly.

Examples:

- repository health informs implementation
- architecture inventories improve refactoring
- technical debt assessments guide modernization
- security findings influence code generation
- dependency graphs improve migration planning
- validation inventories reduce implementation risk

# Constraints

- Do not modify prompt files.
- Do not implement workflow automation.
- Keep recommendations practical and lightweight.
- Emphasize maintainability, consistency, and incremental improvement.
- Avoid complex orchestration unless the value is clearly justified.
- Do not assume knowledge artifacts exist unless they are provided or visible.
- Separate useful knowledge inputs from required knowledge inputs.
- Preserve the difference between a standalone prompt, a knowledge-aware prompt, and a dedicated workflow.

# Expected Output

Produce:

- assessment for each prompt
- ranked list of strongest workflow candidates
- summary of reusable workflow patterns discovered across the prompt library
- recommended standardized knowledge inputs for future workflows
- suggestions for additional repository intelligence that would provide high leverage across multiple prompt categories
- practical next steps for developing workflow prompts one at a time

# Success Criteria

The assessment should identify where prompt workflows can improve through prior knowledge without over-engineering the system. It should reveal reusable workflow primitives that can be shared across prompt categories and should help decide which workflow prompt to build next.
```

## Expected Deliverables

- Prompt-by-prompt workflow opportunity assessment.
- Ranked workflow candidate list.
- Reusable workflow pattern summary.
- Recommended standardized knowledge inputs.
- High-leverage repository intelligence recommendations.
- Practical next-step sequence.

## Best Used When

- A new prompt category has been created.
- You want to decide whether prompts should stay lightweight or become workflow prompts.
- You want reusable workflow primitives instead of one-off prompt-specific automation.
- You are expanding the `golden_rikb` prompt ecosystem.

## Extension Ideas

- Add a scoring rubric for value, complexity, risk, and maintenance cost.
- Generate a workflow development backlog.
- Compare workflow potential across multiple prompt categories.
- Update a prompt roadmap after each assessment.
