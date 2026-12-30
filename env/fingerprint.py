import hashlib
import json
import os
import platform
import subprocess
import sys


def get_cpu_flags():
    try:
        with open("/proc/cpuinfo", "r") as f:
            for line in f:
                if line.startswith("flags"):
                    return line.strip()
    except Exception:
        return "cpu_flags_unavailable"

    return "cpu_flags_missing"


def _capture_uname():
    try:
        return subprocess.check_output(
            ["uname", "-a"],
            shell=False,
            text=True,
            timeout=10,
        ).strip()
    except Exception:
        return "cmd_failed"


def _capture_lsb_release():
    try:
        return subprocess.check_output(
            ["lsb_release", "-a"],
            shell=False,
            text=True,
            timeout=10,
        ).strip()
    except Exception:
        return "cmd_failed"


def _capture_pip_freeze():
    try:
        return subprocess.check_output(
            [sys.executable, "-m", "pip", "freeze"],
            shell=False,
            text=True,
            timeout=30,
        ).strip()
    except Exception:
        return "cmd_failed"


def collect_environment():
    return {
        "python_version": sys.version,
        "platform": platform.platform(),
        "uname": _capture_uname(),
        "lsb_release": _capture_lsb_release(),
        "pip_freeze": _capture_pip_freeze(),
        "cpu_flags": get_cpu_flags(),
    }


def compute_hash(data):
    blob = json.dumps(data, sort_keys=True).encode()
    return hashlib.sha256(blob).hexdigest()


if __name__ == "__main__":
    env_data = collect_environment()
    env_hash = compute_hash(env_data)

    os.makedirs("env", exist_ok=True)

    with open("env/environment.json", "w") as f:
        json.dump(env_data, f, indent=2)

    with open("env/environment_hash.txt", "w") as f:
        f.write(env_hash)

    print("Environment hash:", env_hash)
