with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

old = '<div id="mob-bar">\n\n  <div class="mob-ml">Path <span>Abroad</span> \u2708</div>'
new = '<div id="mob-bar">\n  <button id="mob-btn" onclick="toggleSb()">\u2630</button>\n  <div class="mob-ml">Path <span>Abroad</span> \u2708</div>'

ok = old in html
if ok: html = html.replace(old, new)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('mob-btn restored:', ok)
