# Conventional Commits

> [!info] Purpose
> A convention for writing clear, structured, and consistent commit messages. It helps identify the purpose of each change, improves project history, and simplifies collaboration.

## Commit Structure

```text
<type>(<scope>): <description>
```

| Component | Description |
|---|---|
| `type` | Category of the change |
| `scope` | Optional module, component, or affected area |
| `description` | Brief explanation of the change |

## Common Commit Types

| Type | Description |
|---|---|
| `feat` | Introduces a new feature or functionality |
| `fix` | Fixes a bug or unexpected behavior |
| `docs` | Documentation changes only |
| `style` | Formatting or code style changes without affecting logic |
| `refactor` | Code restructuring without changing functionality |
| `test` | Adds or modifies tests |
| `chore` | Maintenance tasks, dependencies, or configuration |
| `perf` | Performance improvements |
| `build` | Changes to build system or external dependencies |
| `ci` | Changes to CI/CD configuration or automation |
| `revert` | Reverts a previous commit |

## Commit Examples

### Feature

```bash
git commit -m "feat(auth): add email authentication"
```

### Bug Fix

```bash
git commit -m "fix(cart): correct discount calculation"
```

### Documentation

```bash
git commit -m "docs(readme): update installation instructions"
```

### Code Style

```bash
git commit -m "style(api): format endpoint definitions"
```

### Refactoring

```bash
git commit -m "refactor(user): simplify validation logic"
```

### Tests

```bash
git commit -m "test(auth): add login validation tests"
```

### Maintenance

```bash
git commit -m "chore(deps): update project dependencies"
```

### Performance

```bash
git commit -m "perf(query): optimize database retrieval"
```

### Build

```bash
git commit -m "build(docker): update container configuration"
```

### CI/CD

```bash
git commit -m "ci(github): configure workflow pipeline"
```

### Revert

```bash
git commit -m "revert: remove previous authentication change"
```

## Best Practices

- Use the imperative mood in descriptions.
- Keep the description concise and meaningful.
- Use lowercase for type, scope, and description.
- Avoid unnecessary punctuation at the end.
- Define a scope when it adds useful context.
- Each commit should represent a focused change.
- Avoid combining unrelated changes in a single commit.

## Quick Reference

| Example | Purpose |
|---|---|
| `feat:` | New functionality |
| `fix:` | Bug correction |
| `docs:` | Documentation |
| `style:` | Formatting |
| `refactor:` | Code restructuring |
| `test:` | Testing |
| `chore:` | Maintenance |
| `perf:` | Performance |
| `build:` | Build system |
| `ci:` | Automation |
| `revert:` | Reverting changes |

---

## References

- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
- [How to Write a Good Commit Message — freeCodeCamp](https://www.freecodecamp.org/news/how-to-write-a-good-commit-message/)