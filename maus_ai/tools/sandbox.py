import subprocess

class ExecutionSandbox:
    """
    Isolated environment via Podman to run tests and validate suggestions.
    """
    def __init__(self, image: str = "python:3.10-slim"):
        self.image = image

    def run_code(self, code: str) -> str:
        """
        Runs the provided python code inside a Podman container.
        """
        # Escape the code for safe execution in sh -c
        safe_code = code.replace('"', '\\"')
        cmd = [
            "podman", "run", "--rm", 
            self.image, 
            "python", "-c", code
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                return f"SUCCESS:\n{result.stdout}"
            else:
                return f"FAILURE (Exit {result.returncode}):\n{result.stderr}"
        except subprocess.TimeoutExpired:
            return "FAILURE: Execution timed out."
        except Exception as e:
            return f"SYSTEM ERROR: {str(e)}"
