"""Build single-file offline UI. Hashes permit only this exact inline code."""
from pathlib import Path
import hashlib,base64,re,sys
root=Path(__file__).resolve().parents[1]/'app'
html=(root/'index.html').read_text();css=(root/'style.css').read_text()
js='\n'.join(re.sub(r'\bexport\s+(?=(?:const|function)\b)','',re.sub(r'import\s*\{[^}]+\}\s*from\s*[\'\"][^\'\"]+[\'\"];','',(root/name).read_text())) for name in ('engine.mjs','demo.mjs','app.mjs'))
# Wrap to isolate top-level variables from the page. No network or storage.
js='\n(()=>{\n'+js+'\n})();\n'
assert '</script' not in js.lower() and '</style' not in css.lower()
hash_=lambda s:base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()
html=html.replace("script-src 'self'; style-src 'self'",f"script-src 'sha256-{hash_(js)}'; style-src 'sha256-{hash_(css)}'")
html=html.replace('<link rel="stylesheet" href="style.css"><script type="module" src="app.mjs"></script>','<style>'+css+'</style>').replace('</body>','<script>'+js+'</script></body>')
Path(sys.argv[1] if len(sys.argv)>1 else 'mizanflow.html').write_text(html)
