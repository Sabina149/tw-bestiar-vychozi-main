import pathlib

p = pathlib.Path(r'g:\Test bestiář\tw-bestiar-vychozi-main\index.html')
text = p.read_text(encoding='utf-8')
new_text = text.replace(' id="monster"', '')
p.write_text(new_text, encoding='utf-8')
print('Removed duplicate id attributes')
