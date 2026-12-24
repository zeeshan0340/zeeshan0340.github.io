"""Make a single-file offline copy from the same Django templates and public assets."""
import base64
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
os.environ["DJANGO_SETTINGS_MODULE"] = "portfolio.settings"
os.environ["PORTFOLIO_HOSTS"] = "localhost"
import django
django.setup()
from django.test import Client
from showcase.content import PROJECTS

client = Client(HTTP_HOST="localhost")
assets = ROOT / "assets"

def page(path):
    response = client.get(path)
    assert response.status_code == 200
    return re.sub(r'(site\.(?:css|js))\?v=[A-Za-z0-9.-]+',r'\1', response.content.decode("utf-8"))

def uri(path):
    file = assets / path
    mime = {".svg":"image/svg+xml", ".png":"image/png", ".woff2":"font/woff2", ".pdf":"application/pdf"}[file.suffix]
    return "data:"+mime+";base64,"+base64.b64encode(file.read_bytes()).decode("ascii")

def main():
    html = page("/")
    html = html.replace('<main id="main">', '<main id="main"><div id="offline-root">')
    extra = []
    for p in PROJECTS:
        detail = page("/work/" + p['slug'] + "/")
        body = detail.partition('<main id="main">')[2].partition('</main>')[0]
        extra.append('<div data-page="case-'+p['slug']+'" hidden>'+body+'</div>')
    html = html.replace('</main>', '</div>' + ''.join(extra) + '</main>')
    html = re.sub(r'href="/work/([^/]+)/"',r'href="#case-\1"',html)
    html = re.sub(r'href="/\?area=[^#]+#projects"', 'href="#projects"',html)
    html = html.replace('href="/"', 'href="#top"').replace('href="/#','href="#')
    html = html.replace('href="/resume/"','href="'+uri('documents/Zeeshan_Hassan_Resume.pdf')+'"')
    html = re.sub(r'(href|src)="/assets/([^"]+)"',lambda m:m.group(0) if m[2].endswith(('.js','.css')) else m[1]+'="'+uri(m[2])+'"',html)
    css = (assets / "site.css").read_text(encoding="utf-8")
    css = re.sub(r'url\(/assets/([^)]+)\)',lambda m:'url('+uri(m[1])+')',css)
    css = css.replace("main>section",":where(#offline-root)>section")
    html = html.replace('<link rel="stylesheet" href="/assets/site.css">','<style>'+css+'</style>')
    script = (assets / "site.js").read_text(encoding="utf-8")
    script += """
(() => {
 const home=document.getElementById('offline-root');
 const views=[...document.querySelectorAll('[data-page]')];
 const homeTitle=document.title;
 const paint=()=>{
    const id=location.hash.slice(1);
    const view=views.find(v=>v.dataset.page===id);
    if(id!=='contact'){
       home.hidden=!!view;
       views.forEach(v=>{ v.hidden=v!==view; });
       document.title=view? view.querySelector('h1').textContent.replace(/[.]$/,'')+' | Zeeshan Hassan':homeTitle;
    }
    if(view){
       const title=view.querySelector('h1');
       title.tabIndex=-1;title.focus({preventScroll:true});
       window.scrollTo({top:0,behavior:'instant'});
    }else if(id && document.getElementById(id)){
       document.getElementById(id).scrollIntoView({behavior:'instant'});
    }else if(!id)window.scrollTo({top:0,behavior:'instant'});
 };
 window.addEventListener('hashchange',paint);
 paint();
})();
"""
    html = html.replace('<script src="/assets/site.js" defer></script>','')
    html = html.replace('</body>', '<script>'+script+'</script></body>')
    assert not re.search(r'(src|href)="/',html) and 'url(/assets/' not in html
    target = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent/"docs"/"index.html"
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(html,encoding='utf-8')
    print('Offline portfolio created.', target.name, target.stat().st_size, 'bytes')

if __name__ == '__main__':
    main()
