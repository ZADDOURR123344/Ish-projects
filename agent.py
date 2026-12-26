import urllib.request, json, os, subprocess, getpass

if os.path.exists(".key"):
    KEY = open(".key").read().strip()
else:
    KEY = getpass.getpass("Paste Gemini key: ").strip()
    open(".key", "w").write(KEY)
    os.chmod(".key", 0o600)

def ask_ai(prompt):
    data = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent",
        data=data, headers={"Content-Type": "application/json",
        "x-goog-api-key": KEY})
    r = json.loads(urllib.request.urlopen(req, timeout=60).read())
    return r["candidates"][0]["content"]["parts"][0]["text"]

print("\033[35m=== ABDO AGENT v3 ===\033[0m")
while True:
    task = input("\nTask: ")
    if task == "exit":
        break
    history = ""
    for step in range(1, 8):
        files = ", ".join(f for f in os.listdir(".") if f != ".key")
        prompt = f"""You are an agent doing a task step by step.
Files: {files}
Done so far: {history if history else 'nothing'}
Reply with ONLY one JSON, no other text:
{{"tool":"read","arg":"filename"}}
{{"tool":"write","arg":"filename|content"}}
{{"tool":"run","arg":"filename.py"}}
{{"tool":"answer","arg":"final answer in Moroccan Darija"}}
Use answer only when the task is fully done. Do not read README unless needed.
Task: {task}"""
        print(f"Step {step}: thinking...")
        try:
            reply = ask_ai(prompt)
            clean = reply.replace(chr(92) + "033", "ESC")
            data = json.loads(clean[clean.index("{"):clean.rindex("}")+1])
        except Exception as e:
            print("Error:", e)
            break
        tool, arg = data.get("tool"), data.get("arg", "")
        print("Agent wants:", tool, arg[:80])
        if tool == "answer":
            print("\033[32mAgent:\033[0m", arg)
            break
        if tool in ("write", "run") and input("Allow? y/n: ") != "y":
            history += f"Step {step}: user refused {tool}. "
            continue
        try:
            if tool == "read":
                result = open(arg).read()[:500]
            elif tool == "write":
                name, content = arg.split("|", 1)
                open(name, "w").write(content.replace("ESC", chr(92) + "033"))
                result = f"Created {name}"
            elif tool == "run" and arg.endswith(".py"):
                r = subprocess.run(["python3", arg], capture_output=True, text=True, timeout=30)
                result = (r.stdout + r.stderr)[:500]
                print(result)
            else:
                result = "Unknown tool"
        except Exception as e:
            result = f"Error: {e}"
        history += f"Step {step}: {tool} {arg[:50]} -> {result[:200]}. "
