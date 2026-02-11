import subprocess
import sys
import time


def run_process(command, name):
    """Run a process in background"""
    print(f"Starting {name}...")

    return subprocess.Popen(
        command,
        stdout=sys.stdout,
        stderr=sys.stderr,
        text=True
    )


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("AI Avatar System Launcher")
    print("=" * 60)

    # Start Flask Server
    server_process = run_process(
        ["python3", "server.py"],
        "Flask Server"
    )

    # Delay so server starts first
    time.sleep(2)

    # Start LiveKit Agent
    agent_process = run_process(
        ["python3", "agent.py", "dev"],
        "LiveKit Agent"
    )

    print("\nBoth Server and Agent are running.")
    print("Press CTRL+C to stop everything.\n")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nStopping both processes...")

        server_process.terminate()
        agent_process.terminate()

        print("Shutdown complete.")
