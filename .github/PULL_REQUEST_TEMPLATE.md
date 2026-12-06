## Summary

<!-- What does this PR change and why? -->

## Related issues

<!-- e.g. Closes #12 -->

## Type of change

- [ ] Bug fix
- [ ] New feature
- [ ] Refactor / internal change
- [ ] Documentation
- [ ] Packaging / CI

## How was it tested?

<!-- Commands you ran, scenarios you checked, screenshots for UI changes -->

```bash
ruff check .
pytest -q
```

## Checklist

- [ ] `ruff check .` passes
- [ ] `pytest -q` passes (tests added/updated for new behaviour)
- [ ] No secrets, `.env` files or databases committed
- [ ] User-facing strings escaped with `esc()` before HTML rendering
- [ ] Documentation/README updated if behaviour or configuration changed
