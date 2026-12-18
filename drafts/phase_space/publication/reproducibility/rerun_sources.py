"""Rerun the archived Wigner–Husimi sources in isolated directories."""

from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from importlib.metadata import PackageNotFoundError, version
import json
import os
from pathlib import Path
import platform
import re
import shutil
import signal
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic


WOLFRAM = {
    "verify.wl": 180,
    "global_half.wl": 180,
    "coherent_uniform.wl": 180,
    "coherent_multimode.wl": 180,
    "coherent_cutoff.wl": 180,
    "loss_cutoff.wl": 180,
    "loss_output.wl": 180,
    "escape_variation.wl": 180,
    "photon_variation.wl": 180,
    "midpoint.wl": 300,
}

# Run the two PyTorch programs in one lane to avoid competing for GPU memory.
# Each entry is (record name, unmodified script, arguments, wall limit in seconds).
CPU_RUNS = (
    ("midpoint_certificate.py", "midpoint_certificate.py", (), 90),
    ("midpoint_quadratic.py", "midpoint_quadratic.py", (), 90),
    ("coherent_uniform_check.py", "coherent_uniform_check.py", (), 90),
    ("escape_check.py", "escape_check.py", (), 90),
    ("midpoint_polygon.py", "midpoint_polygon.py", (), 90),
    ("midpoint_certificate.extended", "midpoint_certificate.py", ("--extended",), 90),
    ("escape_check.quadrature", "escape_check.py", ("--quadrature",), 120),
)
NUMERICAL_RUNS = (
    ("squeeze_orbits.endpoints", "squeeze_orbits.py", ("--endpoints", "squeeze_endpoints.npz"), 180),
    ("squeeze_orbits.py", "squeeze_orbits.py", (), 180),
    ("structured_far.py", "structured_far.py", (), 300),
)
GPU_RUNS = (
    ("half_order_search.py", "half_order_search.py", (), 240),
    ("squeeze_seeds.py", "squeeze_seeds.py", ("--output", "generated_endpoints.npz"), 240),
)

PYTHON_ENV = {
    "PYTHONOPTIMIZE": "0",
    "PYTHONIOENCODING": "utf-8",
    "OPENBLAS_NUM_THREADS": "2",
    "OMP_NUM_THREADS": "2",
    "MKL_NUM_THREADS": "2",
}


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def tool_info(command):
    try:
        result = subprocess.run(command, capture_output=True, timeout=20, check=False)
        return {
            "argv": command,
            "exit_code": result.returncode,
            "stdout": result.stdout.decode("utf-8", errors="replace").strip(),
            "stderr": result.stderr.decode("utf-8", errors="replace").strip(),
        }
    except (FileNotFoundError, subprocess.TimeoutExpired) as exc:
        return {"argv": command, "error": str(exc)}


def package_info():
    found = {}
    for package in ("numpy", "scipy", "torch", "sympy", "mpmath"):
        try:
            found[package] = version(package)
        except PackageNotFoundError:
            found[package] = None
    return found


def stop_child_tree(process):
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/PID", str(process.pid), "/T", "/F"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False, timeout=10,
        )
    else:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    if process.poll() is None:
        process.kill()
    process.wait(timeout=10)


def run_one(record_name, script_name, arguments, timeout, *, source_files, log_dir, wolfram):
    stdout_path = log_dir / (record_name + ".stdout.txt")
    stderr_path = log_dir / (record_name + ".stderr.txt")
    meta_path = log_dir / (record_name + ".json")
    is_wolfram = script_name.endswith(".wl")
    environment_overrides = {} if is_wolfram else PYTHON_ENV
    command = [wolfram, "-file"] if is_wolfram else [sys.executable, "-u"]
    command.extend([script_name, *arguments])
    meta = {
        "script": script_name, "argv": command, "timeout_seconds": timeout,
        "started_utc": utc_now(), "stdout": stdout_path.name, "stderr": stderr_path.name,
        "environment_overrides": environment_overrides, "status": "RUNNING", "exit_code": None,
    }
    with TemporaryDirectory(prefix=".source-run-", dir=log_dir) as folder:
        work = Path(folder)
        for item in source_files:
            shutil.copy2(item, work / item.name)
        meta["cwd"] = str(work)
        write_json(meta_path, meta)
        start = monotonic()
        with stdout_path.open("wb") as stdout, stderr_path.open("wb") as stderr:
            try:
                with subprocess.Popen(
                    command, cwd=work, env={**os.environ, **environment_overrides},
                    stdout=stdout, stderr=stderr, start_new_session=(os.name != "nt"),
                ) as process:
                    try:
                        meta["exit_code"] = process.wait(timeout=timeout)
                    except subprocess.TimeoutExpired:
                        meta["status"] = "TIMEOUT"
                        stop_child_tree(process)
            except FileNotFoundError as exc:
                meta["status"] = "NOT_RUN"
                stderr.write((str(exc) + "\n").encode("utf-8"))
        meta["elapsed_seconds"] = round(monotonic() - start, 3)
        meta["finished_utc"] = utc_now()
        if meta["status"] == "RUNNING":
            meta["status"] = "OK" if meta["exit_code"] == 0 else "FAIL"
        if record_name == "squeeze_seeds.py" and meta["status"] == "OK":
            generated = work / "generated_endpoints.npz"
            if generated.is_file():
                original = next(item for item in source_files if item.name == "squeeze_endpoints.npz")
                saved = log_dir / generated.name
                shutil.copy2(generated, saved)
                meta["generated_artifact"] = {
                    "path": saved.name, "sha256": digest(saved),
                    "matches_original_file_byte_for_byte": digest(saved) == digest(original),
                }
            else:
                meta["status"] = "FAIL"
                meta["error"] = "Successful process did not create generated_endpoints.npz."
        write_json(meta_path, meta)
    print(f'{record_name:31} {meta["status"]:8} {meta["elapsed_seconds"]:9.3f} s', flush=True)
    return meta


def main():
    publication = Path(__file__).resolve().parents[1]
    default_wolfram = Path(r"C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe")
    wolfram_jobs = tuple((name, name, (), timeout) for name, timeout in WOLFRAM.items())
    lanes = (wolfram_jobs, CPU_RUNS, NUMERICAL_RUNS, GPU_RUNS)
    jobs = [name for lane in lanes for name, _, _, _ in lane]
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=publication.parent / "wigner_husimi")
    parser.add_argument("--logs", type=Path, default=publication / "verification_logs" / "source_runs")
    parser.add_argument("--wolfram", default=shutil.which("wolframscript") or (
        str(default_wolfram) if default_wolfram.is_file() else "wolframscript"))
    parser.add_argument("--only", nargs="+", choices=jobs, help="Rerun selected record names.")
    parser.add_argument("--timeout-scale", type=float, default=1.0, help="Multiply wall-time limits.")
    args = parser.parse_args()
    if not 0 < args.timeout_scale < float("inf"):
        parser.error("--timeout-scale must be positive and finite")

    source_dir = args.source.resolve()
    logs = args.logs.resolve()
    if logs == source_dir or source_dir in logs.parents:
        parser.error("--logs must be outside the source directory")
    source_files = sorted(path for path in source_dir.iterdir() if path.is_file() and (
        path.suffix in {".wl", ".py"} or path.name == "squeeze_endpoints.npz"))
    expected = {script for lane in lanes for _, script, _, _ in lane} | {"squeeze_endpoints.npz"}
    actual = {item.name for item in source_files}
    if actual != expected:
        parser.error(f"source inventory differs: missing {sorted(expected - actual)}; new {sorted(actual - expected)}")

    logs.mkdir(parents=True, exist_ok=True)
    selected = set(args.only or jobs)
    metadata_path = logs / "environment.json"
    if args.only and metadata_path.exists():
        label = ".".join(name for name in jobs if name in selected)
        label = re.sub(r"[^\w.-]", "_", label)[:100]
        metadata_path = logs / f"environment.selected.{label}.json"
    write_json(metadata_path, {
        "utc": utc_now(), "source_dir": str(source_dir), "platform": platform.platform(),
        "python": sys.version, "python_executable": sys.executable, "packages": package_info(),
        "device": tool_info(["nvidia-smi", "--query-gpu=name,driver_version,memory.total", "--format=csv,noheader"]),
        "wolfram": tool_info([args.wolfram, "-code", 'Print[$Version];Print[$SystemID]']),
        "python_environment_overrides": PYTHON_ENV,
        "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
        "source_sha256": {item.name: digest(item) for item in source_files},
        "selected_records": sorted(selected),
        "timeout_scale": args.timeout_scale,
    })

    def run_lane(lane):
        return [run_one(name, script, options, timeout * args.timeout_scale, source_files=source_files,
                        log_dir=logs, wolfram=args.wolfram)
                for name, script, options, timeout in lane if name in selected]

    with ThreadPoolExecutor(max_workers=len(lanes)) as executor:
        results = [item for lane_result in executor.map(run_lane, lanes) for item in lane_result]
    return int(any(item["status"] != "OK" for item in results))


if __name__ == "__main__":
    sys.exit(main())
