import urllib.request, urllib.parse

print("\033[35m=== ABDO AI ===\033[0m")
while True:
    q = input("\nYou: ")
    if q == "exit":
        print("Bye Abdo!")
        break
    print("Thinking...")
    prompt = "Answer short in Moroccan Darija (Arabic script). Question: " + q
    url = "https://text.pollinations.ai/" + urllib.parse.quote(prompt)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        print("\033[32mAI:\033[0m", urllib.request.urlopen(req, timeout=120).read().decode())
    except Exception as e:
        if "402" in str(e):
            print("Wait 1 minute, free limit. Then ask again.")
        else:
            print("Error:", e)
