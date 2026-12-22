from pathlib import Path
import json
from playwright.sync_api import sync_playwright
from xml.etree import ElementTree
root=Path('production')
urls=[u.text for u in ElementTree.parse(root/'sitemap.xml').iter() if u.tag.endswith('}loc')]
origin=urls[0].rstrip('/')
assert len(set(urls)) == 17
assert not list(root.rglob('.htpasswd*'))
assert 'AuthUserFile' not in (root/'.htaccess').read_text()
assert 'Allow: /' in (root/'robots.txt').read_text()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 p=b.new_page()
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 def serve(route):
    url=route.request.url
    if url.startswith(('https://www.googletagmanager.com/','https://www.google-analytics.com/','https://region1.google-analytics.com/')):
        return route.abort()
    if not url.startswith(origin+'/'):
        errors.append(url)
        return route.abort()
    f=root/url[len(origin)+1:].split('?')[0]
    if f.is_dir():f=f/'index.html'
    if not f.exists():
        errors.append(url)
        return route.abort()
    route.fulfill(path=str(f))
 p.route('**/*',serve)
 for url in urls:
    p.goto(url)
    assert p.locator('link[rel=canonical]').get_attribute('href')==url
    assert p.locator('nav a[href="/#trial"]').count()
    for s in p.locator('script[type="application/ld+json"]').all_text_contents():json.loads(s)
    for href in p.locator('a').evaluate_all('(els)=>els.map(e=>e.href)'):
        if href.startswith(origin+'/'): assert href.split('#')[0] in urls or (root/href[len(origin)+1:]).is_file(),href
 p.goto(origin+'/')
 assert p.locator('.offer a').count()==1
 assert 'fp_sid=kiwiauto' in p.locator('.offer a').first.get_attribute('href')
 assert not errors,errors
 print('Passed',len(urls),'production routes')
 b.close()
