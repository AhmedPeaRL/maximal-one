def build_validator_command(
    python_executable,
    validation_script,
    report_path,
):
    return [
        str(python_executable),
        str(validation_script),
        "--report-path",
        str(report_path),
    ]
