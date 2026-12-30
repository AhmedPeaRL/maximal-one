import subprocess
import unittest
from unittest.mock import call, patch

from env import fingerprint


class EnvironmentFingerprintTests(unittest.TestCase):

    @patch(
        "env.fingerprint.platform.platform",
        return_value="test-platform",
    )
    @patch("env.fingerprint.subprocess.check_output")
    def test_commands_use_fixed_argv_without_shell(
        self,
        mocked_check_output,
        mocked_platform,
    ):
        mocked_check_output.side_effect = [
            "uname output\n",
            "lsb output\n",
            "pip output\n",
        ]

        result = fingerprint.collect_environment()

        self.assertEqual(result["platform"], "test-platform")
        self.assertEqual(result["uname"], "uname output")
        self.assertEqual(result["lsb_release"], "lsb output")
        self.assertEqual(result["pip_freeze"], "pip output")

        mocked_platform.assert_called_once_with()

        self.assertEqual(
            mocked_check_output.call_args_list,
            [
                call(
                    ["uname", "-a"],
                    shell=False,
                    text=True,
                    timeout=10,
                ),
                call(
                    ["lsb_release", "-a"],
                    shell=False,
                    text=True,
                    timeout=10,
                ),
                call(
                    [
                        fingerprint.sys.executable,
                        "-m",
                        "pip",
                        "freeze",
                    ],
                    shell=False,
                    text=True,
                    timeout=30,
                ),
            ],
        )

    @patch(
        "env.fingerprint.platform.platform",
        return_value="test-platform",
    )
    @patch("env.fingerprint.subprocess.check_output")
    def test_command_failure_returns_stable_fallback(
        self,
        mocked_check_output,
        mocked_platform,
    ):
        mocked_check_output.side_effect = [
            subprocess.CalledProcessError(
                1,
                ["uname", "-a"],
            ),
            "lsb output\n",
            "pip output\n",
        ]

        result = fingerprint.collect_environment()

        self.assertEqual(result["platform"], "test-platform")
        self.assertEqual(result["uname"], "cmd_failed")
        self.assertEqual(result["lsb_release"], "lsb output")
        self.assertEqual(result["pip_freeze"], "pip output")

        mocked_platform.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
