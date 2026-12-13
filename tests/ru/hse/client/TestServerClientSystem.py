import os
import shutil
import subprocess
import time
from pathlib import Path
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_server(process: subprocess.Popen[str], log_path: Path) -> None:
    deadline = time.monotonic() + 12
    while process.poll() is None and time.monotonic() < deadline:
        if "Server is running on http://localhost:7000" in log_path.read_text(
            encoding="utf-8", errors="replace"
        ):
            return
        time.sleep(0.1)
    output = log_path.read_text(encoding="utf-8", errors="replace")
    raise RuntimeError(f"Bundled server did not start\n{output}")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield "external-server"
            return

        project_root = Path(__file__).resolve().parents[4]
        jar_path = project_root / "server" / "HomeTask04Java.jar"
        java = shutil.which("java")
        if java is None:
            pytest.fail("Java is required to run the bundled test server")

        work_dir = tmp_path_factory.mktemp("server")
        log_path = work_dir / "server.log"
        with log_path.open("w", encoding="utf-8") as log:
            with subprocess.Popen(
                [str(Path(java).resolve()), "-jar", str(jar_path)],
                cwd=work_dir,
                stdin=subprocess.PIPE,
                stdout=log,
                stderr=subprocess.STDOUT,
                text=True,
            ) as process:
                try:
                    _wait_server(process, log_path)
                    yield "local-server"
                finally:
                    self._stop_server(process)

    @staticmethod
    def _stop_server(process: subprocess.Popen[str]) -> None:
        try:
            process.communicate("stop\n", timeout=5)
        except subprocess.TimeoutExpired:
            process.terminate()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        # arrange
        login = f"register_{uuid4().hex}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        login = f"relogin_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)
