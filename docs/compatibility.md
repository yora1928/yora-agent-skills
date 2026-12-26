# Compatibility

## Format compatibility

Skills use the portable Agent Skills convention: a directory containing `SKILL.md` with YAML frontmatter, at minimum `name` and `description`. Optional supporting directories may include `scripts/`, `references/`, and `assets/`.

## Product compatibility

The format is intended to be reusable across agent products that implement Agent Skills. This repository has not independently tested every skill in every product or version. Product-specific discovery paths, tool permissions, metadata extensions, and activation behavior can differ.

Treat compatibility as **format-oriented, not a guarantee of identical behavior**. Before using a skill, verify:

- The product supports the Agent Skills format.
- The product can discover the individual skill directory.
- Required tools are available and permitted.
- The product's security and confirmation settings meet the skill's safety requirements.

## Portability notes

- Core skill instructions avoid platform-specific tool names unless the skill explicitly calls for them.
- Command examples identify their operating-system context when needed.
- No `allowed-tools` frontmatter is used because support is experimental and varies by implementation.
- Skills do not assume network access, shell access, or write access unless the task and host environment provide it.
