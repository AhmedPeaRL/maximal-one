import socket
import subprocess
import unittest
import urllib.request
from unittest.mock import patch

from api.public_reproduce_endpoint import run_external_reproduction


class RetiredApiEgressTests(unittest.TestCase):

    def test_retired_helper_cannot_start_process_or_network(self):
        with (
            patch("subprocess.run") as run,
            patch("subprocess.Popen") as popen,
            patch("subprocess.call") as call,
            patch("os.system") as system,
            patch("socket.create_connection") as connect,
            patch("urllib.request.urlopen") as urlopen,
        ):
            with self.assertRaisesRegex(
                RuntimeError,
                "PUBLIC_REPRODUCTION_HELPER_RETIRED"
            ):
                run_external_reproduction({"sample": "test"})

            run.assert_not_called()
            popen.assert_not_called()
            call.assert_not_called()
            system.assert_not_called()
            connect.assert_not_called()
            urlopen.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
