# NOTE: author-workspace script; adjust the paths before running.
import json,glob,os
D={}
for f in sorted(glob.glob('../data/*.json')):
    j=json.load(open(f)); D[os.path.basename(f)[:-5]]=j
js="/* Generated from bnbc-2020-data/data/*.json by scripts/build_data_js.py — do not edit by hand */\nconst BNBC_DATA = "+json.dumps(D,ensure_ascii=False)+";\nif (typeof module !== 'undefined') module.exports = BNBC_DATA;\n"
for d in ('bnbc-seismic-calculator','bnbc-quick-lookup'):
    open(f'/home/claude/b5/{d}/data.js','w',encoding='utf-8').write(js)
print(len(js))
