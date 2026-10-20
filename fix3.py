with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('>\u00e2\u02dc\u00b0<', '>\u2630<')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('done')
