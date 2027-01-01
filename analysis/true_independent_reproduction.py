import subprocess
import tempfile
import os
import re
import hashlib
import json
import shutil

REPO_URL = "https://github.com/ahmedpearl/maximal-one.git"


def is_full_git_sha(value):
    return (
        isinstance(value, str)
        and re.fullmatch(r"[0-9a-fA-F]{40}", value) is not None
    )

def is_supported_github_ref(value):
    if not isinstance(value, str):
        return False

    allowed_shape = (
        (
            value.startswith("refs/heads/")
            and len(value) > len("refs/heads/")
        )
        or (
            value.startswith("refs/tags/")
            and len(value) > len("refs/tags/")
        )
        or (
            re.fullmatch(
                r"refs/pull/[0-9]+/merge",
                value,
            ) is not None
        )
    )

    if not allowed_shape:
        return False

    # Enforce Git ref-format restrictions without spawning a process.
    if value == "@" or value.endswith((".", "/")):
        return False

    if value.startswith("/") or "//" in value or ".." in value:
        return False

    if "@{" in value:
        return False

    if any(
        ord(char) <= 32
        or ord(char) == 127
        or char in "~^:?*[\\\\"
        for char in value
    ):
        return False

    components = value.split("/")

    if any(
        not component
        or component.startswith(".")
        or component.endswith(".lock")
        for component in components
    ):
        return False

    return True


VOLATILE_KEYS = {
    "timestamp",
    "_environment",
    "_sealed",
    "generated_at",
    "runtime",
    "execution_time",
    "host",
}

def sha256_text(data):
    return hashlib.sha256(
        data.encode("utf-8")
    ).hexdigest()

def run_fresh_clone(target, ref):
    if not is_full_git_sha(target):
        raise RuntimeError(
            "A full 40-character hexadecimal target SHA is required."
        )

    if not is_supported_github_ref(ref):
        raise RuntimeError(
            "GITHUB_REF is missing or is not a supported GitHub event ref."
        )

    target = target.lower()

    tmp = tempfile.mkdtemp(
        prefix="maximal_one_reproduction_"
    )

    try:
        print("Cloning fresh repository...")

        subprocess.run(
            [
                "git",
                "clone",
                "--filter=blob:none",
                REPO_URL,
                tmp,
            ],
            check=True,
        )

        fetched_ref = "refs/hcm/event"

        print("Fetching exact workflow event ref:", ref)

        subprocess.run(
            [
                "git",
                "fetch",
                "--no-tags",
                "origin",
                f"+{ref}:{fetched_ref}",
            ],
            cwd=tmp,
            check=True,
        )

        print("Verifying target commit belongs to event ref...")

        subprocess.run(
            [
                "git",
                "merge-base",
                "--is-ancestor",
                target,
                fetched_ref,
            ],
            cwd=tmp,
            check=True,
        )

        subprocess.run(
            [
                "git",
                "checkout",
                "--detach",
                target,
            ],
            cwd=tmp,
            check=True,
        )

        actual_head = subprocess.check_output(
            [
                "git",
                "rev-parse",
                "HEAD",
            ],
            cwd=tmp,
            text=True,
        ).strip().lower()

        if actual_head != target:
            raise RuntimeError(
                "Fresh checkout HEAD does not match "
                "the required GITHUB_SHA."
            )

        print("Verified exact checkout commit:", actual_head)

        return tmp

    except Exception:
        shutil.rmtree(tmp, ignore_errors=True)
        raise


def normalize_object(obj):
    if isinstance(obj, dict):
        return {
            key: normalize_object(value)
            for key, value in sorted(obj.items())
            if key not in VOLATILE_KEYS
        }

    if isinstance(obj, list):
        return [
            normalize_object(value)
            for value in obj
        ]

    if isinstance(obj, float):
        return float(
            format(obj, ".8f")
        )

    return obj

def normalize_report(raw):
    data = json.loads(raw)

    cleaned = normalize_object(data)

    return json.dumps(
        cleaned,
        sort_keys=True,
        separators=(",", ":"),
    )

def load_report(path):
    with open(
        path,
        "r",
        encoding="utf-8",
    ) as f:
        return f.read()

def prepare_canonical_inputs(path, env):
    print(
        "Preparing deterministic canonical inputs..."
    )

    subprocess.run(
        [
            "python",
            "scripts/prepare_canonical_inputs.py",
        ],
        cwd=path,
        check=True,
        env=env,
    )

def run_pipeline(path):
    print(
        "Running independent canonical pipeline..."
    )

    env = os.environ.copy()

    env["PYTHONPATH"] = (
        path
        + os.pathsep
        + env.get("PYTHONPATH", "")
    )

    env.update({
        "PYTHONHASHSEED": "42",
        "OMP_NUM_THREADS": "1",
        "OPENBLAS_NUM_THREADS": "1",
        "MKL_NUM_THREADS": "1",
        "NUMEXPR_NUM_THREADS": "1",
        "MKL_DYNAMIC": "FALSE",
        "OMP_DYNAMIC": "FALSE",
        "VECLIB_MAXIMUM_THREADS": "1",
        "BLIS_NUM_THREADS": "1",
    })

    prepare_canonical_inputs(
        path,
        env,
    )

    subprocess.run(
        [
            "python",
            "scripts/generate_report.py",
            "--seed",
            "42",
            "--canonical",
        ],
        cwd=path,
        check=True,
        env=env,
    )

    report_path = os.path.join(
        path,
        "artifacts",
        "canonical_report.json",
    )

    if not os.path.exists(report_path):
        raise RuntimeError(
            "Independent pipeline did not produce "
            "canonical_report.json"
        )

    return load_report(
        report_path
    )

def extract_required_structure(data):
    return {
        "spectral_profile": {
            "estimated_alpha":
                data["spectral_profile"]["estimated_alpha"],
            "bootstrap_mean":
                data["spectral_profile"]["bootstrap_mean"],
            "bootstrap_std":
                data["spectral_profile"]["bootstrap_std"],
        },

        "statistical_test": {
            "p_value":
                data["statistical_test"]["p_value"],
            "valid":
                data["statistical_test"]["valid"],
        },

        "cross_method_validation": {
            "primary_method":
                data[
                    "cross_method_validation"
                ]["primary_method"],

            "validation_method":
                data[
                    "cross_method_validation"
                ]["validation_method"],

            "agreement_delta":
                data[
                    "cross_method_validation"
                ]["agreement_delta"],
        },

        "dataset_audit": {
            "analysis_length":
                data["dataset_audit"][
                    "analysis_length"
                ],

            "analysis_sha256":
                data["dataset_audit"][
                    "analysis_sha256"
                ],
        },
    }

def compare():
    local_report_path = os.path.join(
        "artifacts",
        "canonical_report.json",
    )

    if not os.path.exists(
        local_report_path
    ):
        raise RuntimeError(
            "Local canonical report is missing"
        )

    local_raw = load_report(
        local_report_path
    )

    local_norm = normalize_report(
        local_raw
    )

    local_data = json.loads(
        local_norm
    )

    local_fingerprint = sha256_text(
        local_norm
    )

    target = os.environ.get(
        "GITHUB_SHA"
    )

    if not target:
        raise RuntimeError(
            "GITHUB_SHA is required for independent "
            "reproduction. Refusing to reproduce an "
            "unspecified repository state."
        )

    if not is_full_git_sha(target):
        raise RuntimeError(
            "GITHUB_SHA must be a full 40-character "
            "hexadecimal commit SHA."
        )

    target = target.lower()

    ref = os.environ.get(
        "GITHUB_REF"
    )

    if not ref:
        raise RuntimeError(
            "GITHUB_REF is required for independent "
            "reproduction. Refusing to use the default branch."
        )

    if not is_supported_github_ref(ref):
        raise RuntimeError(
            "GITHUB_REF is not an accepted GitHub event ref."
        )

    external_repo = None

    try:
        external_repo = run_fresh_clone(
            target,
            ref,
        )

        external_raw = run_pipeline(
            external_repo
        )

        external_norm = normalize_report(
            external_raw
        )

        external_data = json.loads(
            external_norm
        )

        external_fingerprint = sha256_text(
            external_norm
        )

        local_required = (
            extract_required_structure(
                local_data
            )
        )

        external_required = (
            extract_required_structure(
                external_data
            )
        )

        structure_match = (
            local_required
            ==
            external_required
        )

        fingerprint_match = (
            local_fingerprint
            ==
            external_fingerprint
        )

        print(
            "LOCAL FINGERPRINT:",
            local_fingerprint,
        )

        print(
            "EXTERNAL FINGERPRINT:",
            external_fingerprint,
        )

        print(
            "STRUCTURE MATCH:",
            structure_match,
        )

        print(
            "FINGERPRINT MATCH:",
            fingerprint_match,
        )

        if not fingerprint_match:
            print(
                "⚠️ Full canonical fingerprint mismatch."
            )

            local_dataset_audit = (
                local_data.get(
                    "dataset_audit",
                    {}
                )
            )

            external_dataset_audit = (
                external_data.get(
                    "dataset_audit",
                    {}
                )
            )

            print(
                "LOCAL DATASET AUDIT:",
                json.dumps(
                    local_dataset_audit,
                    sort_keys=True,
                ),
            )

            print(
                "EXTERNAL DATASET AUDIT:",
                json.dumps(
                    external_dataset_audit,
                    sort_keys=True,
                ),
            )

        independent_replay_verified = bool(
            structure_match
            and fingerprint_match
        )

        artifact = {
            # Backward-compatible field retained for the existing CI contract.
            # Its meaning is explicitly limited to clean-checkout
            # computational reproducibility.
            "independent_replay_verified":
                independent_replay_verified,

            "clean_checkout_reproducibility_verified":
                independent_replay_verified,

            "computational_reproducibility_verified":
                independent_replay_verified,

            "scientific_replication_verified":
                False,

            "environment_independence":
                False,

            "laboratory_independence":
                False,

            "implementation_independence":
                False,

            "fingerprint_match":
                fingerprint_match,

            "structure_match":
                structure_match,

            "local_fingerprint":
                local_fingerprint,

            "external_fingerprint":
                external_fingerprint,

            "comparison_method":
                "normalized_full_canonical_report",

            "normalization_precision":
                8,

            "volatile_keys_removed":
                sorted(
                    VOLATILE_KEYS
                ),

            "scientific_role":
                "clean_checkout_computational_reproducibility_gate",

            "reproduction_scope":
                "fresh_public_repository_checkout_same_runner",

            "independent_code_checkout":
                True,

            "independent_execution_environment":
                False,

            "external_laboratory_replication":
                False,

            "independent_implementation_replication":
                False,

            "independent_scientific_replication":
                False,

            "verification_method":
                "fresh_git_clone_exact_commit_clean_input_rebuild",

            "source_commit":
                target,

            "runner_independence":
                "same_workflow_runner",

            "verification_scope":
                "computational_reproducibility_only",

            "canonical_input_preparation":
                "scripts/prepare_canonical_inputs.py",

            "status":
                (
                    "verified"
                    if independent_replay_verified
                    else "failed"
                ),
        }

        os.makedirs(
            "artifacts",
            exist_ok=True,
        )

        with open(
            "artifacts/"
            "external_replay_verification.json",
            "w",
            encoding="utf-8",
        ) as f:
            json.dump(
                artifact,
                f,
                indent=2,
                sort_keys=True,
            )

        if not independent_replay_verified:
            print(
                "❌ CLEAN-CHECKOUT COMPUTATIONAL REPRODUCIBILITY FAILED"
            )
            return False

        print(
            "✅ CLEAN-CHECKOUT COMPUTATIONAL REPRODUCIBILITY VERIFIED"
        )

        return True

    finally:
        if external_repo:
            shutil.rmtree(
                external_repo,
                ignore_errors=True,
            )

if __name__ == "__main__":
    ok = compare()

    if not ok:
        raise SystemExit(1)
