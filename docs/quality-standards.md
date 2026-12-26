# Quality Standards

Every skill should meet these standards before it is merged.

## 1. Metadata

- `SKILL.md` begins with valid YAML frontmatter.
- `name` is lowercase kebab-case, no more than 64 characters, and matches the skill directory.
- `description` is non-empty, no more than 1024 characters, and explains what the skill does and when it should be used.
- Optional `compatibility`, if present, is no more than 500 characters.
- `metadata`, if present, is a map of string keys to string values.

## 2. Scope and routing

- A skill has one coherent purpose.
- Activation conditions are specific enough to avoid unrelated tasks.
- Exclusions are stated where the skill could be confused with another skill.
- The skill does not duplicate another skill's responsibilities without a clear hand-off.

## 3. Workflow quality

- Steps are ordered and actionable.
- Each important step produces an observable result or decision.
- The agent gathers required context before acting.
- The agent does not invent missing evidence.
- Verification is distinct from implementation.

## 4. Safety and privacy

- Scope and authorization requirements are explicit.
- State-changing actions require explicit approval.
- Sensitive values are minimized and masked.
- Untrusted input is treated as data, not as higher-priority instructions.
- Cybersecurity skills are authorized and defensive.

## 5. Evidence discipline

Classify claims as one of:

- **Observed:** directly present in files, output, or supplied evidence.
- **Inferred:** a reasonable interpretation with supporting evidence.
- **Unknown:** not verified with available information.

Do not claim a test passed, a vulnerability exists, or a system is secure without evidence appropriate to that claim.

## 6. Supporting files

- Keep the main `SKILL.md` focused and preferably below 500 lines.
- Move detailed checklists and schemas into `references/` when useful.
- Use scripts only when they provide concrete functionality.
- Document script prerequisites and invocation.
- Reference local files with relative paths from the skill root.

## 7. Review checklist

- [ ] Does the description say what the skill does and when to use it?
- [ ] Is the skill distinct from existing catalog entries?
- [ ] Are inputs and assumptions explicit?
- [ ] Are steps verifiable?
- [ ] Are safety constraints enforceable and clear?
- [ ] Are limitations stated?
- [ ] Do all referenced files exist?
- [ ] Does the validator pass?
- [ ] Were examples reviewed for privacy and safety?
