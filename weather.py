import urllib.request

req = urllib.request.Request('https://wttr.in/Agadir?format=3', headers={'User-Agent': 'curl/7.68.0'})
with urllib.request.urlopen(req) as response:
    print(response.read().decode('utf-8').strip())
