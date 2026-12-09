# cologs

[![Build Status](https://github.com/nullscry/cologs/actions/workflows/ci.yml/badge.svg)](https://github.com/nullscry/cologs/actions/workflows/ci.yml)
[![PyPI Version](https://img.shields.io/pypi/v/cologs.svg)](https://pypi.python.org/pypi/cologs)

A simple colorful wrapper around `logger` from Python Standard Library with no dependencies. cologs sends its colorful output both to the terminal and into logs/cologs.log. The cologs.log file is rotated inside the logs folder when it gets large enough.

## Installation

```sh
uv add cologs
# or
pip install cologs
```

## Usage

```python
from cologs import get_cologs

cologs = get_cologs()
cologs.debug("Debug message")
cologs.info("Info message")
cologs.warning("Warning message")
cologs.error("Error message")
cologs.critical("Critical message")
```

## Terminal output

<img src="./assets/stdout.svg" alt="cologs output in a terminal: each log level in its own color.">

## Log file

The same records, without color codes, go to `logs/cologs.log`:

```text
[Wed, 09 Dec 2026 15:31:44] DEBUG [example.py.<module>:4] Debug message
[Wed, 09 Dec 2026 15:31:44] INFO [example.py.<module>:5] Info message
[Wed, 09 Dec 2026 15:31:44] WARNING [example.py.<module>:6] Warning message
[Wed, 09 Dec 2026 15:31:44] ERROR [example.py.<module>:7] Error message
[Wed, 09 Dec 2026 15:31:44] CRITICAL [example.py.<module>:8] Critical message
```

## Development

Uses [uv](https://docs.astral.sh/uv/) and [ruff](https://docs.astral.sh/ruff/):

```sh
uv run pytest
uv run ruff check
uv run ruff format
```

## License

[MIT](LICENSE)
