import subprocess
from typing import Optional


class AuthSessionTerm:
    """Is used to authenticate 1Password and keep the shell open to run many commands.
    \nNeed to be use with a with statment."""

    def __init__(self) -> None:
        self.powershell: Optional[subprocess.Popen] = None

    def __enter__(self) -> subprocess.Popen:
        self.powershell = subprocess.Popen(
            ["powershell.exe", "-Command", "-"],  # Start PowerShell and keep it running
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,  # Ensures communication is done with strings instead of bytes
        )
        return self.powershell

    def __exit__(self, exc_type, exc_value, traceback):
        if self.powershell:
            self.powershell.stdin.close()
            self.powershell.terminate()
            self.powershell.wait()
