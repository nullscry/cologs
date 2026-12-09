import logging
import os
import re

import pytest

from cologs import COLOGS_FILE, COLOGS_FOLDER, CustomFormatter, get_cologs

LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
MESSAGES = ("Check", "My", "Testing", "Message", "Out")
ANSI = re.compile(r"\x1b\[[0-9;]*m")


def log_one_of_each(cologs):
    for level, message in zip(LEVELS, MESSAGES, strict=True):
        getattr(cologs, level.lower())(message)


def file_lines():
    with open(os.path.join(COLOGS_FOLDER, COLOGS_FILE)) as f:
        return f.read().splitlines()


def stdout_lines(capsys):
    return capsys.readouterr().out.splitlines()


def test_file_has_each_level_and_message():
    log_one_of_each(get_cologs())

    lines = file_lines()
    assert len(lines) == len(LEVELS)
    for level, message, line in zip(LEVELS, MESSAGES, lines, strict=True):
        assert f"] {level} [" in line
        assert line.endswith(message)


def test_stdout_has_each_level_and_message(capsys):
    log_one_of_each(get_cologs())

    lines = stdout_lines(capsys)
    assert len(lines) == len(LEVELS)
    for level, message, line in zip(LEVELS, MESSAGES, lines, strict=True):
        assert f"] {level} [" in line
        assert message in line


def test_stdout_is_colored_and_file_is_plain(capsys):
    log_one_of_each(get_cologs())

    colors = (
        CustomFormatter.grey,
        CustomFormatter.green,
        CustomFormatter.yellow,
        CustomFormatter.red,
        CustomFormatter.bold_red,
    )
    for color, line in zip(colors, stdout_lines(capsys), strict=True):
        assert line.startswith(color)
        assert line.endswith(CustomFormatter.reset)
    for line in file_lines():
        assert not ANSI.search(line)


def test_stdout_matches_file_apart_from_color(capsys):
    log_one_of_each(get_cologs())

    stdout = [ANSI.sub("", line) for line in stdout_lines(capsys)]
    assert stdout == file_lines()


def test_level_filtering():
    cologs = get_cologs(default_level=logging.WARNING)
    log_one_of_each(cologs)

    lines = file_lines()
    assert [line.split("] ")[1].split(" ")[0] for line in lines] == list(LEVELS[2:])


def test_repeated_calls_do_not_duplicate_output(capsys):
    first = get_cologs()
    second = get_cologs()
    second.info("Only once")

    assert first is second
    assert len(file_lines()) == 1
    assert len(stdout_lines(capsys)) == 1


def test_creates_missing_log_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path / "elsewhere")
    get_cologs().info("hello")

    assert os.path.isfile(os.path.join(COLOGS_FOLDER, COLOGS_FILE))


def reset_logger(name=""):
    logger = logging.getLogger(name)
    for handler in logger.handlers[:]:
        handler.close()
        logger.removeHandler(handler)
    logger.setLevel(logging.WARNING)
    if hasattr(logger, "_cologs_configured"):
        del logger._cologs_configured


@pytest.fixture(autouse=True)
def isolated_cwd(tmp_path, monkeypatch):
    # cologs writes to a folder relative to the current directory, so run
    # each test inside its own temporary directory, with a fresh logger.
    (tmp_path / "elsewhere").mkdir()
    monkeypatch.chdir(tmp_path)
    reset_logger()
    yield
    reset_logger()
