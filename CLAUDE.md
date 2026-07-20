# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:

- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:

- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:

- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:

- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:

```txt
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

---

**These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.

---

## Code Style Conventions

### MANDATORY CODING STANDARDS

**CRITICAL**: All code written in this repository MUST follow these standards:

#### Language and Documentation

- **Language**: ALL code, comments, docstrings, and variable names MUST be in English
- **Type Hints**: Mandatory for all functions, methods, and class attributes
- **Docstrings**: Every class, method, and function MUST have detailed docstrings in Google/NumPy style
- **Quotes**: Use single quotes `'...'` for strings (enforced by Ruff), not double quotes `"..."`

#### Naming Conventions

- **Functions/Variables**: `snake_case`
- **Classes**: `PascalCase`
- **Constants**: `UPPER_SNAKE_CASE`

#### Inline Comments

- **Language**: English only
- **Style**: Lowercase first letter (e.g., `# this is a comment`, not `# This is a comment`)
- **Usage**: Use sparingly, only for complex logic that isn't self-explanatory

#### Documentation Format Template

```python
def example_function(param1: int, param2: str, optional_param: float = 1.0) -> Tuple[np.ndarray, Dict[str, Any]]:
    """
    Brief description of the function.

    Args:
        param1: Description of param1.
        param2: Description of param2.
        optional_param: Description of optional parameter. Defaults to 1.0.

    Returns:
        Tuple containing:
            - np.ndarray: Description of array returned.
            - Dict[str, Any]: Description of dictionary returned.

    Raises:
        ValueError: When invalid parameters are provided.

    Example:
        >>> result_array, result_dict = example_function(42, 'test')
        >>> print(result_array.shape)
    """
    # complex calculation follows
    intermediate_result = param1 * optional_param

    return create_array(intermediate_result), {'param': param2}
```

---
