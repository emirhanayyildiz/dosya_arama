# File Search Utility

A local Python desktop tool for finding files by name within a selected folder.

## Features

- Recursively search file names under a chosen directory.
- Case-insensitive substring matching.
- Do not follow symbolic links.
- Limit output to 500 results.
- No network access and no external dependencies.

## Requirements

- Python 3.10+
- Tkinter

## Run

```bash
python dosya_arama.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Privacy

Search is performed locally on the selected folder. File contents are not uploaded or read.

## License

MIT. See [LICENSE](LICENSE).
