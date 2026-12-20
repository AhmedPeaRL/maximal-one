"""Offline fail-closed test for the retired Python helper (not an HTTP route)."""
import socket
import subprocess
import unittest
from unittest.mock import patch

from api.public_reproduce_endpoint import run_external_reproduction


class PythonRetiredHelperMatrixTests(unittest.TestCase):
    def test_helper_raises_before_network_subprocess_or_socket(self):
        with patch("subprocess.run", side_effect=AssertionError("subprocess called")) as run, \
             patch("urllib.request.urlopen", side_effect=AssertionError("urlopen called")) as urlopen, \
             patch("socket.create_connection", side_effect=AssertionError("socket called")) as connect:
            with self.assertRaisesRegex(RuntimeError, "PUBLIC_REPRODUCTION_HELPER_RETIRED"):
                run_external_reproduction({"payload": "must not execute"})
        run.assert_not_called()
        urlopen.assert_not_called()
        connect.assert_not_called()


if __name__ == "__main__":
    unittest.main()
