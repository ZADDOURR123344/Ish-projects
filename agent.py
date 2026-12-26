import urllib.request, urllib.parse, json, os, subprocess

def ask_ai(prompt):
    url = "https://text.pollinations.ai/" + urllib.parse.quote(prompt)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=120).read().decode()

print("\033[35m=== ABDO AGENT ===\033[0m")
while True:
    task = input("\nTask: ")
    if task == "exit":
        break
    files = ", ".join(os.listdir("."))
    prompt = f"""You are an agent. Files here: {files}
Reply with ONLY one JSON, no other text:
{{"tool":"list","arg":""}} to list files
{{"tool":"read","arg":"filename"}} to read a file
{{"tool":"write","arg":"filename|content"}} to create a file
{{"tool":"run","arg":"filename.py"}} to run python
{{"tool":"answer","arg":"your answer in Moroccan Darija"}}
Task: {task}"""
    print("Thinking...")
    try:
        reply = ask_ai(prompt)
        print("Raw:", reply)
        clean = reply.replace(chr(92) + "033", "ESC")
        data = json.loads(clean[clean.index("{"):clean.rindex("}")+1])
    except Exception as e:
        print("Error or wait 1 minute:", e)
        continue
    tool, arg = data.get("tool"), data.get("arg", "")
    print("Agent wants:", tool, arg)
    if tool == "answer":
        print("\033[32mAgent:\033[0m", arg)
    elif input("Allow? y/n: ") != "y":
        print("Cancelled")
    elif tool == "list":
        print(os.listdir("."))
    elif tool == "read":
        print(open(arg).read())
    elif tool == "write":
        name, content = arg.split("|", 1)
        open(name, "w").write(content.replace("ESC", chr(92) + "033"))
        print("Created", name)
    elif tool == "run" and arg.endswith(".py"):
        subprocess.run(["python3", arg])
