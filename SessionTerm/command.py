from subprocess import Popen


def run(command: str, authenticated_shell: Popen) -> str:
    """Run a command in PowerShell and read the output."""
    termination_marker = "END_OF_COMMAND_OUTPUT"
    command = f"{command}; Write-Host '{termination_marker}'"

    # Send the command to PowerShell
    authenticated_shell.stdin.write(command + "\n")
    authenticated_shell.stdin.flush()
    # Read output until the termination marker
    output_lines = []
    for line in iter(authenticated_shell.stdout.readline, ""):
        line = line.strip()
        if termination_marker in line:
            break
        output_lines.append(line)

    output = "\n".join(output_lines)
    try:
        return output
    finally:
        output = None
        output_lines = None
        command = None
        line = None
