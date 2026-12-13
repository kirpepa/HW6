import argparse
import shlex
import subprocess
import sys
from pathlib import Path
from textwrap import indent
from typing import TextIO


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_PATH = PROJECT_ROOT / "static-analysis.md"
CHECKS = {
    "black": ("Black", ("black", "--check", "--diff")),
    "flake8": ("Flake8", ("flake8", "--extend-ignore=CCR001", "src")),
    "complexity": (
        "Когнитивная сложность (CCR001)",
        ("flake8", "--select=CCR001", "--max-cognitive-complexity=7", "src"),
    ),
    "pyrefly": ("Pyrefly", ("pyrefly", "check", "--config", "pyrefly.toml")),
    "vulture": ("Vulture", ("vulture", "src", "vulture_whitelist.py")),
    "bandit": ("Bandit", ("bandit", "-r", "src")),
    "pytest": ("Pytest", ("pytest", "-q")),
}


def black_commands(arguments: tuple[str, ...]) -> list[tuple[str, ...]]:
    # Black starts a multiprocessing manager for --diff with multiple files.
    paths = []
    for directory in ("src", "tests", "scripts"):
        files = sorted(
            path.relative_to(PROJECT_ROOT).as_posix()
            for path in (PROJECT_ROOT / directory).rglob("*")
            if path.suffix in {".py", ".pyi"} and path.is_file()
        )
        if not files:
            raise FileNotFoundError(f"В {directory}/ нет файлов Python")
        paths.extend(files)
    paths.append("vulture_whitelist.py")
    return [(*arguments, path) for path in paths]


def run_command(arguments: tuple[str, ...], report: TextIO) -> int:
    args = ("-m", *arguments)
    command = shlex.join(("python", *args))
    print(f"$ {command}", flush=True)
    result = subprocess.run(
        (sys.executable, *args),
        cwd=PROJECT_ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    output = result.stdout.rstrip("\n")
    if output:
        print(output)
    print(f"Код возврата: {result.returncode}", flush=True)
    report.write(f"`{command}`\n\nКод возврата: `{result.returncode}`.\n\n")
    report.write(indent(output or "(консольного вывода нет)", "    ") + "\n\n")
    return result.returncode


def run_check(name: str, report: TextIO) -> int:
    label, arguments = CHECKS[name]
    commands = black_commands(arguments) if name == "black" else [arguments]
    report.write(f"\n## {label}\n\n")
    exit_code = 0
    for command in commands:
        command_status = run_command(command, report)
        if exit_code == 0:
            exit_code = command_status
    if len(commands) > 1:
        report.write(f"Код возврата этапа: `{exit_code}`.\n\n")
    return exit_code


def main() -> int:
    parser = argparse.ArgumentParser(description="Статический анализ и тесты")
    parser.add_argument("check", choices=CHECKS, nargs="?")
    selected = parser.parse_args().check
    checks = (selected,) if selected else CHECKS
    start_report = selected is None or selected == "black"
    with REPORT_PATH.open("w" if start_report else "a", encoding="utf-8") as report:
        if start_report:
            report.write("# Фактическая часть отчёта\n")
        for name in checks:
            exit_code = run_check(name, report)
            if exit_code:
                return exit_code
    return 0


if __name__ == "__main__":
    sys.exit(main())
