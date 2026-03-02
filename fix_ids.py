import pathlib

p = pathlib.Path(r'g:\Test bestiář\tw-bestiar-vychozi-main\index.html')
text = p.read_text(encoding='utf-8')
new = text.replace(' class="monster-card" id="monster"',' class="monster-card"')
if text != new:
    p.write_text(new, encoding='utf-8')
    print('updated ids')
else:
    print('no change')
