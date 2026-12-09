"""Check Car Buddy's Milestone 5 behavior with a local practice server."""
import json
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import openai
import assistant


def main():
    checks = []
    message = [{"role": "user", "content": "My used-car budget is $15,000."}]
    with tempfile.TemporaryDirectory() as temporary:
        assistant.LOG_FILE = str(Path(temporary) / "practice.jsonl")
        with open(Path(temporary) / "server.log", "w") as server_log:
            server = subprocess.Popen([sys.executable, str(ROOT / "milestone_5/practice_api.py")], stdout=server_log, stderr=server_log)
            try:
                for attempt in range(50):
                    if server.poll() is not None:
                        raise RuntimeError("Practice server could not start; check port 8765.")
                    try:
                        with socket.create_connection(("127.0.0.1", 8765), timeout=0.1):
                            break
                    except OSError:
                        time.sleep(0.1)
                else:
                    raise RuntimeError("Practice server did not become ready.")

                def configure(mode, tries=1, timeout=5):
                    assistant.client.close()
                    assistant.client = openai.OpenAI(base_url=f"http://127.0.0.1:8765/{mode}/v1", api_key="practice-only", max_retries=0, timeout=timeout)
                    assistant.MAX_TRIES = tries

                configure("normal")
                reply, usage = assistant.get_reply_with_usage(message)
                assert "Practice reply" in reply and usage["input_tokens"] > 0
                checks.append("Normal response and token usage passed")

                configure("busy", tries=3)
                assert "Practice reply" in assistant.get_reply(message)
                checks.append("429 retries recovered on third attempt")

                configure("down", tries=2)
                try:
                    assistant.get_reply(message)
                    raise AssertionError("Expected service failure")
                except openai.InternalServerError:
                    checks.append("503 failure propagated after retry limit")

                configure("slow", timeout=0.2)
                try:
                    assistant.get_reply(message)
                    raise AssertionError("Expected timeout")
                except openai.APITimeoutError:
                    checks.append("Slow response triggered configured timeout")

                configure("normal")
                assistant.MAX_HISTORY_TURNS = 1
                history = [
                    {"role": "user", "content": "Old budget $20,000"},
                    {"role": "assistant", "content": "Understood"},
                    {"role": "user", "content": "New budget $12,000"},
                    {"role": "assistant", "content": "Updated"},
                    {"role": "user", "content": "Which cars fit?"},
                ]
                reply = assistant.get_reply(history)
                assert "3 messages" in reply and "New budget $12,000" in reply
                checks.append("History trimming retained the latest complete turn")

                assistant.SUMMARIZE_OLDER_TURNS = True
                request, recent, summary_usage = assistant.build_request(history)
                assert "Summary of the earlier conversation:" in request and len(recent) == 3 and summary_usage["input_tokens"] > 0
                checks.append("Summary call and usage passed with simulated summary content")
                assistant.SUMMARIZE_OLDER_TURNS = False

                stream_usage = {"input_tokens": 0, "output_tokens": 0}
                reply = "".join(assistant.stream_reply(message, stream_usage))
                assert "Practice reply" in reply and stream_usage["output_tokens"] > 0
                checks.append("Streaming text and final usage passed")

                assistant.PRICE_PER_MILLION_INPUT_TOKENS = 1
                assistant.PRICE_PER_MILLION_OUTPUT_TOKENS = 2
                assert abs(assistant.estimate_cost(1000, 500) - 0.002) < 1e-9
                checks.append("Cost arithmetic passed with synthetic rates")
                logs = [json.loads(line) for line in Path(assistant.LOG_FILE).read_text().splitlines()]
                assert any(row.get("error") for row in logs)
                assert any(row.get("reply") for row in logs)
                checks.append("Success and failure logging passed")
            finally:
                assistant.client.close()
                server.terminate()
                server.wait(timeout=10)
    print("\n".join(checks))
    print(f"PASS: {len(checks)} practice checks. Production settings were unchanged.")


if __name__ == "__main__":
    main()
