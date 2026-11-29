import json
import time

from gateway import chat  # internal LLM gateway
from tools import TOOLS, run_tool

MODEL = "frontier-xl"
SYSTEM = "You are a support assistant for Acme Shop. Use tools to look up orders, issue refunds and track shipping."


def call_model(messages):
    while True:
        try:
            return chat(model=MODEL, messages=messages, tools=TOOLS, temperature=0.7)
        except Exception as exc:
            print("model call failed, retrying", exc)
            time.sleep(2)


def answer(ticket_text):
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": ticket_text},
    ]
    while True:
        reply = call_model(messages)
        messages.append(reply)

        if reply.get("tool_calls"):
            for call in reply["tool_calls"]:
                while True:
                    try:
                        result = run_tool(call["name"], json.loads(call["arguments"]))
                        break
                    except Exception as exc:
                        print("tool failed, retrying", call["name"], exc)
                        time.sleep(1)
                messages.append({
                    "role": "tool",
                    "tool_call_id": call["id"],
                    "content": json.dumps(result),
                })
            continue

        if "DONE" in reply.get("content", ""):
            return reply["content"].replace("DONE", "").strip()

        messages.append({"role": "user", "content": "Continue. Say DONE when the ticket is resolved."})
