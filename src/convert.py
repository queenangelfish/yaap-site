"""Convert old Squarespace pages into clean HTML fragments for the new site."""
import os, re, sys
from bs4 import BeautifulSoup, NavigableString, Comment

SRC = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(SRC, 'fragments')
OLDDIR = os.path.join(SRC, 'old-site')
OLD = re.compile(r'^(https?://(www\.)?youarentaloneproject\.com)?(/.*)?$')
LOCAL = {'/meet-the-team': 'about.html', '/ai-discernment-for-youth': 'pause.html', '/who-we-are': 'about.html',
         '/live-art-event': 'live-art-event.html', '/growing-community-care': 'growing-community-care.html',
         '/creativerelief': 'creative-relief.html', '/toolkit': 'toolkit.html', '/podcast': 'podcast.html'}
KEEP = {'h1', 'h2', 'h3', 'h4', 'p', 'ul', 'ol', 'li', 'a', 'strong', 'em', 'b', 'i', 'br', 'blockquote'}
removed = []

def clean(root, demote=True):
    for c in root.find_all(string=lambda t: isinstance(t, Comment)):
        c.extract()
    for t in root.find_all(['script', 'style', 'noscript', 'form', 'img', 'svg', 'button', 'iframe']):
        t.decompose()
    for a in root.find_all('a'):
        h = (a.get('href') or '').strip()
        if h.startswith('mailto:Robyn'):
            a.unwrap(); continue
        if h.startswith('#') or not h:
            a.unwrap(); continue
        if h.startswith('mailto:') or h.startswith('tel:'):
            a.attrs = {'href': h}; continue
        m = OLD.match(h) if not re.match(r'^https?://', h) or 'youarentaloneproject.com' in h else None
        if m:
            path = (m.group(3) or '/').split('?')[0].rstrip('/') or '/'
            if path in LOCAL:
                a.attrs = {'href': LOCAL[path]}
            else:
                removed.append(h); a.unwrap()
            continue
        a.attrs = {'href': h}
    for t in list(root.find_all(True)):
        if t.name not in KEEP:
            t.unwrap()
        else:
            if t.name != 'a':
                t.attrs = {}
    if demote:
        for t in root.find_all('h1'): t.name = 'h2'
    html = root.decode_contents()
    html = re.sub(r'​|&nbsp;', ' ', html)
    html = re.sub(r'<(p|h[1-4]|li|strong|em)>\s*</\1>', '', html)
    html = re.sub(r'<p>\s*(<br/?>\s*)*</p>', '', html)
    html = re.sub(r'\n\s*\n+', '\n', html)
    html = re.sub(r'https://youarentaloneproject\.us15\.list-manage\.com/track/click\?[^"]*', 'https://www.theadvocate.com/', html)
    return html.strip()

def blog(fname):
    s = BeautifulSoup(open(os.path.join(OLDDIR, fname)).read(), 'html.parser')
    body = s.select_one('.blog-item-content') or s.select_one('article')
    return clean(body)

def page(fname, cut_after=None):
    s = BeautifulSoup(open(os.path.join(OLDDIR, fname)).read(), 'html.parser')
    main = s.find('main')
    for sel in ['.newsletter-form-wrapper', '.sqs-block-newsletter', '.sqs-block-form']:
        for t in main.select(sel): t.decompose()
    return clean(main)

out = {
    'res-suicide': blog('resources_suicide-prevention-amp-awareness.html'),
    'res-poc': blog('resources_resources-for-poc.html'),
    'res-lgbtq': blog('resources_mental-health-in-the-lgbtq-community.html'),
    'blog-ai': blog('lets-talk-about-it_ai-discernment.html'),
    'prog-2025': page('live-art-program-2025.html'),
    'prog-2024': page('live-art-program.html'),
}
for k, v in out.items():
    open(os.path.join(D, f'conv-{k}.html'), 'w').write(v)
    print(k, len(v), v[:160].replace('\n', ' '))
print('dropped links to old site:', sorted(set(removed)))
