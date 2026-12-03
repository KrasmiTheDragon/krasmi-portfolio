# Bakes the English page content into the HTML files so search engines, link previews and visitors without JavaScript see real text.
# The scripts still run and take over (language, filters, themes). Re-run after changing text in assets/data.js:  python3 scripts/prerender.py
import pathlib,re
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parent.parent
SK='<div><h3>%s</h3><div class="skl v16"></div><div class="skl ln"></div><div class="skl ln sh"></div></div>'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':900})
    pg.route('**/cdn.simpleicons.org/**',lambda r:r.abort());pg.route('**/decapi.me/**',lambda r:r.abort());pg.route('**/fonts.g*/**',lambda r:r.abort())
    for f in sorted(root.glob('*.html')):
        s=f.read_text(encoding='utf8');m=re.search(r'(<body[^>]*>)(.*)(</body>)',s,re.S)
        scripts=''.join(re.findall(r'<script src="assets/[^"]+"></script>',m.group(2)))
        pg.goto(f.as_uri()+'?lang=en');pg.wait_for_timeout(700)
        html=pg.evaluate("""()=>{const l=document.getElementById('latest');if(l){l.removeAttribute('aria-busy');l.innerHTML=''}
        document.querySelectorAll('.top').forEach(e=>e.hidden=true);const c=document.body.cloneNode(true);c.querySelectorAll('script').forEach(e=>e.remove());return c.innerHTML}""")
        if 'id="latest"' in html:html=re.sub(r'(<div id="latest"[^>]*>)</div>',lambda mm:mm.group(1)+SK%'Krasmi'+SK%'Life of Krasmi'+'</div>',html,count=1)
        f.write_text(s[:m.start(2)]+html+scripts+s[m.end(2):],encoding='utf8');print('baked',f.name)
    b.close()
