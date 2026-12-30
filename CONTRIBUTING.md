# Help improve TraceTack

Start with a small public example where an answer is wrong, confusing or missing evidence. Include the prompt, assistant used, expected behavior and observed result. Remove credentials and personal information before sharing it.

For a change, explain which user decision improves and show the example that demonstrates it. Keep instructions near the mode that needs them. Run these checks from the project folder.

```sh
python3 scripts/validate.py
python3 -m unittest discover -s examples/booking
```

The booking guide intentionally conflicts with its implementation. Preserve that teaching example unless the example itself is the subject of the change. Use the [behavioral exercises](evaluations/README.md) to evaluate changes to agent instructions. Record which cases were actually run.
