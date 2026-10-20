with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

old = '<button id="scroll-top" onclick="window.scrollTo({top:0,behavior:\'smooth\'})">&#x2191;</button>'
new = '<button id="scroll-top" onclick="window.scrollTo({top:0,behavior:\'smooth\'})">&#x2191;</button>\n<button id="scroll-down" onclick="window.scrollTo({top:document.body.scrollHeight,behavior:\'smooth\'})">&#x2193;</button>'

# Try unicode version too
old2 = '<button id="scroll-top" onclick="window.scrollTo({top:0,behavior:\'smooth\'})">\u2191</button>'
new2 = '<button id="scroll-top" onclick="window.scrollTo({top:0,behavior:\'smooth\'})">\u2191</button>\n<button id="scroll-down" onclick="window.scrollTo({top:document.body.scrollHeight,behavior:\'smooth\'})">\u2193</button>'

ok1 = old in html
ok2 = old2 in html
if ok1: html = html.replace(old, new)
elif ok2: html = html.replace(old2, new2)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('ok1:', ok1, 'ok2:', ok2)
