"""Run the tvb_library test suite inside the pyjs/emscripten runtime.

This file is mounted at /work by ``wasm-tests/run.sh`` and executed by
pyjs-code-runner in headless chromium.  ``tvb`` and ``tvb_data`` are already
installed in the packed wasm environment, so we only need to locate the
upstream tests that ship inside the wheel.
"""

import glob
import os
import sys

import pytest

import tvb


# Tests that cannot work in the wasm build for environmental reasons.  These
# are skipped (rather than deleted) so the report still shows what was not
# exercised.
WASM_SKIPS = [
    # tvb-gdist is a C++ extension and has no emscripten build.
    (
        "patterns_test.py::TestPatterns::test_stimulisurface",
        "requires tvb-gdist (not available for emscripten-wasm32)",
    ),
    (
        "coupling_test.py::TestCouplingShape::test_shape",
        "requires tvb-gdist (not available for emscripten-wasm32)",
    ),
    (
        "monitors_test.py::TestProjectionMonitorsWithSubcorticalRegions::"
        "test_surface_sim_with_projections",
        "requires tvb-gdist (not available for emscripten-wasm32)",
    ),
    (
        "monitors_test.py::TestProjectionMonitorsWithNoSubcortical::"
        "test_surface_sim_with_projections",
        "requires tvb-gdist (not available for emscripten-wasm32)",
    ),
    (
        "simulator_test.py::TestSimulator::test_simulator_surface[True-False]",
        "requires tvb-gdist (not available for emscripten-wasm32)",
    ),
    (
        "simulator_test.py::TestSimulator::test_simulator_surface[False-False]",
        "requires tvb-gdist (not available for emscripten-wasm32)",
    ),
    # Emscripten cannot spawn a host Python subprocess for isolated dfungen
    # or backend import tests.
    (
        "test_cpp_codegen_and_packaging.py::test_dfungen_pure_numpy_isolated_and_no_std_complex",
        "requires spawning a Python subprocess (not supported in Emscripten/WASM)",
    ),
    (
        "test_cpp_codegen_and_packaging.py::test_dfungen_expr2cpp_hardening_and_hermetic_pregen",
        "requires spawning a Python subprocess (not supported in Emscripten/WASM)",
    ),
    (
        "test_cpp_codegen_and_packaging.py::test_dfungen_hermetic_cold_process_isolation",
        "requires spawning a Python subprocess (not supported in Emscripten/WASM)",
    ),
    (
        "test_cpp_codegen_and_packaging.py::test_dfungen_hermetic_detaches_all_parent_package_bindings",
        "requires spawning a Python subprocess (not supported in Emscripten/WASM)",
    ),
    (
        "test_cpp_codegen_and_packaging.py::test_classic_python_backend_does_not_import_cpp",
        "requires spawning a Python subprocess (not supported in Emscripten/WASM)",
    ),
]


class WasmSkipPlugin:
    def pytest_collection_modifyitems(self, config, items):
        for item in items:
            for pattern, reason in WASM_SKIPS:
                if pattern in item.nodeid:
                    item.add_marker(pytest.mark.skip(reason=reason))
                    break


def main():
    tests = os.path.join(os.path.dirname(os.path.abspath(tvb.__file__)), "tests", "library")
    if not os.path.isdir(tests):
        raise SystemExit(f"tvb_library tests not found at {tests}")

    paths = [tests]
    extra = []

    # run.sh runs the suite in chunks (a fresh browser per chunk keeps the
    # wasm memory ceiling out of the way).  Non-option lines are paths or
    # globs relative to the tests directory; option lines are pytest arguments.
    chunk_file = "/work/chunk.txt"
    if os.path.exists(chunk_file):
        with open(chunk_file) as handle:
            lines = [line.strip() for line in handle if line.strip()]
        if lines:
            paths = []
            ignored = set()
            for line in lines:
                if line.startswith("-"):
                    if line.startswith(("--ignore=", "--ignore-glob=")):
                        flag, val = line.split("=", 1)
                        if not os.path.isabs(val):
                            val = os.path.join(tests, val)
                        if flag == "--ignore":
                            ignored.add(os.path.normpath(val))
                        else:
                            ignored.update(os.path.normpath(p) for p in glob.glob(val))
                        extra.append(f"{flag}={val}")
                    else:
                        extra.append(line)
                else:
                    target = line if os.path.isabs(line) else os.path.join(tests, line)
                    matched = sorted(glob.glob(target))
                    paths.extend(matched if matched else [target])
            if ignored:
                paths = [p for p in paths if os.path.normpath(p) not in ignored]
            if not paths:
                paths = [tests]

    args = [
        "-q",
        "-p",
        "no:cacheprovider",
        "--basetemp=/tmp/tvbl-pytest",
        "--tb=short",
        "-rf",
        *extra,
        *paths,
    ]

    print("pytest", " ".join(args), flush=True)
    code = pytest.main(args, plugins=[WasmSkipPlugin()])
    print(f"pytest exit code: {code}", flush=True)
    if code != 0:
        raise SystemExit(code)


if __name__ == "__main__":
    main()
