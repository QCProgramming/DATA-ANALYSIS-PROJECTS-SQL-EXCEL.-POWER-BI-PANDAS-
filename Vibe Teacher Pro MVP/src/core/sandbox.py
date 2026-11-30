import subprocess
import os


class Sandbox:
    def __init__(self):
        # We ensure we have a temporary folder for sandbox runs
        self.temp_dir = "data/logs/sandbox_runs"
        os.makedirs(self.temp_dir, exist_ok=True)

    def execute_code(self, code_str):
        """Executes a string of Python code in a isolated process."""
        file_path = os.path.join(self.temp_dir, "temp_execution.py")

        with open(file_path, "w") as f:
            f.write(code_str)

        try:
            # Runs the code and captures output/errors
            result = subprocess.run(
                ["python", file_path],
                capture_output=True,
                text=True,
                timeout=5  # Safety timeout
            )
            if result.returncode == 0:
                return {"status": "success", "output": result.stdout}
            else:
                return {"status": "error", "error": result.stderr}
        except Exception as e:
            return {"status": "error", "error": str(e)}


# Simple test of the sandbox
if __name__ == "__main__":
    sandbox = Sandbox()
    test_code = "print('Hello from the Sandbox!')"
    print(sandbox.execute_code(test_code))