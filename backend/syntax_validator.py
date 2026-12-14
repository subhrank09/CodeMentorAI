import ast
import os
import re
import shutil
import subprocess
import tempfile


def validate_syntax(code: str, language: str = "python") -> dict:

    language = language.lower().strip()

    if not code or not code.strip():
        return {
            "valid": False,
            "language": language,
            "error": "Code editor is empty. Please enter some code.",
            "line": None,
            "column": None,
        }

    # ---------------- PYTHON VALIDATION ----------------
    if language == "python":

        try:
            ast.parse(code)

            return {
                "valid": True,
                "language": "python",
                "error": None,
                "line": None,
                "column": None,
            }

        except SyntaxError as exc:

            return {
                "valid": False,
                "language": "python",
                "error": exc.msg,
                "line": exc.lineno,
                "column": exc.offset,
            }

    # ---------------- JAVA VALIDATION ----------------
    elif language == "java":

        javac = shutil.which("javac")

        if not javac:
            return {
                "valid": False,
                "language": "java",
                "error": "Java compiler (javac) is not installed.",
                "line": None,
                "column": None,
            }

        # Match public class name with temporary filename.
        class_match = re.search(
            r"\bpublic\s+(?:final\s+|abstract\s+)?class\s+(\w+)",
            code
        )

        class_name = (
            class_match.group(1)
            if class_match
            else "CodeMentorTemp"
        )

        with tempfile.TemporaryDirectory() as temp_dir:

            java_file = os.path.join(
                temp_dir,
                f"{class_name}.java"
            )

            with open(java_file, "w", encoding="utf-8") as file:
                file.write(code)

            try:
                result = subprocess.run(
                    [
                        javac,
                        "-proc:none",
                        "-Xmaxerrs",
                        "10",
                        "-d",
                        temp_dir,
                        java_file,
                    ],
                    capture_output=True,
                    text=True,
                    timeout=10,
                )

                if result.returncode == 0:
                    return {
                        "valid": True,
                        "language": "java",
                        "error": None,
                        "line": None,
                        "column": None,
                    }

                error_output = result.stderr or result.stdout

                match = re.search(
                    rf"{re.escape(java_file)}:(\d+):\s*(?:error:\s*)?(.*)",
                    error_output
                )

                return {
                    "valid": False,
                    "language": "java",
                    "error": (
                        match.group(2).strip()
                        if match
                        else error_output.strip()[:1000]
                    ),
                    "line": int(match.group(1)) if match else None,
                    "column": None,
                }

            except subprocess.TimeoutExpired:
                return {
                    "valid": False,
                    "language": "java",
                    "error": "Java syntax validation timed out.",
                    "line": None,
                    "column": None,
                }

    # ---------------- C++ VALIDATION ----------------
    elif language == "cpp":

        compiler = shutil.which("g++") or shutil.which("clang++")

        if not compiler:
            return {
                "valid": False,
                "language": "cpp",
                "error": "C++ compiler (g++ or clang++) is not installed.",
                "line": None,
                "column": None,
            }

        with tempfile.TemporaryDirectory() as temp_dir:

            cpp_file = os.path.join(
                temp_dir,
                "codementor_temp.cpp"
            )

            with open(cpp_file, "w", encoding="utf-8") as file:
                file.write(code)

            try:
                result = subprocess.run(
                    [
                        compiler,
                        "-std=c++17",
                        "-fsyntax-only",
                        cpp_file,
                    ],
                    capture_output=True,
                    text=True,
                    timeout=10,
                )

                if result.returncode == 0:
                    return {
                        "valid": True,
                        "language": "cpp",
                        "error": None,
                        "line": None,
                        "column": None,
                    }

                error_output = result.stderr or result.stdout

                match = re.search(
                    r":(\d+):(\d+):\s*error:\s*(.*)",
                    error_output
                )

                return {
                    "valid": False,
                    "language": "cpp",
                    "error": (
                        match.group(3).strip()
                        if match
                        else error_output.strip()[:1000]
                    ),
                    "line": int(match.group(1)) if match else None,
                    "column": int(match.group(2)) if match else None,
                }

            except subprocess.TimeoutExpired:
                return {
                    "valid": False,
                    "language": "cpp",
                    "error": "C++ syntax validation timed out.",
                    "line": None,
                    "column": None,
                }

    # ---------------- UNSUPPORTED LANGUAGE ----------------
    else:

        return {
            "valid": False,
            "language": language,
            "error": f"Unsupported programming language: {language}",
            "line": None,
            "column": None,
        }