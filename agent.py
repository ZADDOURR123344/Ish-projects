import urllib.request, json, re, os, subprocess, getpass
KEY = open(".key").read().strip()
def ask_ai(prompt):
    data = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    for model in ["gemini-3.6-flash", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]:
        try:
            req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/" + model + ":generateContent", data=data, headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
            r = json.loads(urllib.request.urlopen(req, timeout=120).read())
            return r["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            print(model, "failed, trying next...")
    raise Exception("All models busy, try again")

print("\033[35m=== ABDO AGENT v4 ===\033[0m")
while True:
    task = input("\nTask: ")
    if task == "exit": break
    memory = open("memory.txt").read()[-800:] if os.path.exists("memory.txt") else "none"
    history = ""
    for step in range(1, 13):
        files = ", ".join(f for f in os.listdir(".") if f not in (".key", "memory.txt"))
        prompt = f"""Agent step by step. Files: {files}
Memory: {memory}
Done: {history if history else 'nothing'}
Reply ONLY one JSON:
{{"tool":"read","arg":"file"}}
{{"tool":"write","arg":"file|content"}}
{{"tool":"edit","arg":"file","old":"old text","new":"new text"}}
{{"tool":"run","arg":"file.py"}}
{{"tool":"fetch","arg":"https://example.com"}}
{{"tool":"git","arg":"commit message"}}
{{"tool":"answer","arg":"answer in Moroccan Darija"}}
Prefer edit for existing files. If run errors, read, fix with edit, run again. Answer only when it works.
Task: {task}"""
        print(f"Step {step}: thinking...")
        try:
            reply = ask_ai(prompt).replace(chr(92) + "033", "ESC")
            try:
                data = json.loads(reply[reply.index("{"):reply.rindex("}")+1])
            except Exception:
                m = re.search(r'"tool"\s*:\s*"(\w+)"\s*,\s*"arg"\s*:\s*"(.*)"\s*}?\s*$', reply[reply.index('{'):], re.S)
                arg = m.group(2).replace('\\n', '\n').replace('\\"', '"')
                data = {'tool': m.group(1), 'arg': arg}
        except Exception as e:
            print("Error:", e); break
        tool, arg = data.get("tool"), data.get("arg", "")
        print("Agent wants:", tool, arg[:80])
        if tool == "answer":
            print("\033[32mAgent:\033[0m", arg)
            open("memory.txt", "a").write(f"Task: {task} -> {arg}\n")
            break
        if tool in ("write", "edit", "run", "git") and input("Allow? y/n: ") != "y":
            history += f"Step {step}: refused {tool}. "; continue
        try:
            if tool == "read":
                result = open(arg).read()[:800]
            elif tool == "write":
                name, content = arg.split("|", 1)
                open(name, "w").write(content.replace("ESC", chr(92) + "033"))
                result = f"Created {name}"
            elif tool == "edit":
                text = open(arg).read()
                old = data.get("old", "").replace("ESC", chr(92) + "033")
                new = data.get("new", "").replace("ESC", chr(92) + "033")
                if old not in text:
                    result = "Edit failed: old not found, read again"
                else:
                    open(arg, "w").write(text.replace(old, new, 1))
                    result = f"Edited {arg}"
            elif tool == "fetch":
                req = urllib.request.Request(arg, headers={"User-Agent": "Mozilla/5.0"})
                html = urllib.request.urlopen(req, timeout=30).read().decode(errors="ignore")
                result = re.sub("<[^>]+>", " ", html)[:800]
                print(result[:300])
            elif tool == "git":
                subprocess.run(["git", "add", "."])
                subprocess.run(["git", "commit", "-m", arg])
                token = open(".token").read().strip()
                url = "https://ZADDOURR123344:" + token + "@github.com/ZADDOURR123344/ish-projects.git"
                r = subprocess.run(["git", "push", url, "main"], capture_output=True, text=True, timeout=60)
                result = (r.stdout + r.stderr).replace(token, "***")[:500]
                print(result)
            elif tool == "run" and arg.endswith(".py"):
                r = subprocess.run(["python3", arg], capture_output=True, text=True, timeout=30)
                result = (r.stdout + r.stderr)[:800]
                print(result)
            else:
                result = "Unknown tool"
        except Exception as e:
            result = f"Error: {e}"
        history += f"Step {step}: {tool} {arg[:50]} -> {result[:300]}. "
