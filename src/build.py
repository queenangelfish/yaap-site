import re, os
SRC = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(SRC, 'fragments')          # page sections and converted old-site content
OUT = os.environ.get('OUT') or os.path.join(SRC, '..', 'public')
ARTIFACT = os.environ.get('ARTIFACT') == '1'  # 1 = build the Claude preview variant (no iframes, wrapper-less home page)
SITE_URL = 'https://www.youarentaloneproject.com'
sec = lambda n: open(os.path.join(D, f'sec-{n}.html')).read()
OLD = 'https://www.youarentaloneproject.com'

LINKS = {'#pause': 'pause.html', '#incubator': 'growing-community-care.html', '#baton-rouge': 'live-art-event.html',
         '#toolkit': 'toolkit.html', '#programs': 'index.html#programs', '#top': 'index.html', '#about': 'about.html',
         '#support': 'support.html', f'{OLD}/contact': 'support.html#contact', f'{OLD}/support-the-project': 'support.html#give',
         f'{OLD}/growing-community-care': 'growing-community-care.html#interest', f'{OLD}/resources': 'toolkit.html#resources'}
def fix(h):
    for a, b in LINKS.items():
        h = h.replace(f'href="{a}"', f'href="{b}"')
    return h

# ---------- CSS ----------
css = open(os.path.join(SRC, 'style.base.css')).read()
css = re.sub(r'nav\{display:flex;gap:22px.*?\n', 'nav{display:flex;gap:22px;margin-left:auto;font-weight:500;font-size:15px;align-items:center}\n', css)
css += '''
nav>a[aria-current],.drop summary[data-on]{text-decoration:underline;text-decoration-color:var(--y);text-decoration-thickness:3px;text-underline-offset:6px}
.drop{position:relative}
.drop summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:6px;min-height:44px}
.drop summary::-webkit-details-marker{display:none}
.drop summary::after{content:"";width:7px;height:7px;border:solid currentColor;border-width:0 2px 2px 0;transform:translateY(-2px) rotate(45deg)}
.drop div{position:absolute;left:-14px;top:46px;background:var(--bg);border:1px solid var(--line);border-radius:14px;padding:8px;display:grid;min-width:250px;box-shadow:0 8px 24px rgb(0 0 0/.08)}
.drop div a{padding:10px 12px;border-radius:8px;text-decoration:none}
.drop div a:hover,.drop div a[aria-current]{background:var(--soft)}
.btn.sm{min-height:40px;padding:0 16px;font-size:15px}
.menu b{font:700 13px Glacial,Roboto,sans-serif;color:var(--mute);padding:10px 12px 2px}
.menu div a[aria-current]{background:var(--soft);border-radius:8px}
.phero{padding-bottom:clamp(32px,4vw,56px)}
.phero h1{font-size:clamp(42px,6vw,76px)}
.phero .sub{margin-top:16px;max-width:40ch}
.phero.split{align-items:end}
.crumb{display:inline-block;margin-bottom:16px;font-weight:500;font-size:15px;color:var(--mute);text-decoration:none}
.crumb:hover{color:var(--ink)}
.wide{width:100%;height:clamp(260px,38vw,520px);object-fit:cover;border-radius:22px;display:block}
.gallery{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:28px}
.gallery img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:16px;display:block}
.ticks{list-style:none;padding:0;margin:12px 0 0;display:grid;gap:8px}
.ticks li{padding-left:26px;position:relative}
.ticks li::before{content:"";position:absolute;left:0;top:.5em;width:12px;height:12px;border-radius:50%;background:var(--y)}
.tiers{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:32px}
.tiers>div{border:1px solid #3a3833;border-radius:20px;padding:26px}
.note{font-size:15px;color:var(--mute)}
.next{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:24px}
.next a{display:block;padding:22px;border-radius:18px;background:var(--soft);text-decoration:none}
.next a b{display:block;font-size:20px;margin-bottom:4px}
.next a:hover{outline:2px solid var(--ink)}
.tkgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:24px;margin-top:28px}
.tkcard{display:flex;flex-direction:column;text-decoration:none;border:1px solid var(--line);border-radius:18px;overflow:hidden;background:var(--bg)}
.tkcard img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;border-bottom:1px solid var(--line)}
.tkcard b{font-size:19px;line-height:1.25;margin:16px 18px 6px}
.tkcard span{color:var(--mute);font-size:15px;margin:0 18px;flex:1}
.tkcard em{font-style:normal;font-weight:700;font-size:15px;margin:14px 18px 18px;text-decoration:underline;text-decoration-color:var(--y);text-decoration-thickness:3px;text-underline-offset:5px}
.tkcard:hover{border-color:var(--ink)}
.tkbanner{width:100%;height:auto;border-radius:22px;display:block}
.podgrid{display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr);gap:clamp(24px,4vw,56px);margin-top:48px;align-items:start}
.podcover{width:100%;border-radius:20px;display:block;position:sticky;top:96px}
.vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:24px;margin-top:24px}
.vcard{display:flex;flex-direction:column;text-decoration:none}
.thumb{position:relative;display:block;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#040203}
.thumb img,.thumb iframe{width:100%;height:100%;object-fit:cover;display:block;border:0}
.thumb i{position:absolute;left:50%;top:50%;width:60px;height:60px;margin:-30px 0 0 -30px;border-radius:50%;background:var(--y)}
.thumb i::after{content:"";position:absolute;left:24px;top:19px;border-style:solid;border-width:11px 0 11px 18px;border-color:transparent transparent transparent #040203}
.vcard b{margin-top:12px;font-size:18px;line-height:1.3}
.vcard em{font-style:normal;font-weight:700;font-size:15px;margin-top:6px;text-decoration:underline;text-decoration-color:var(--y);text-decoration-thickness:3px;text-underline-offset:5px}
.vcard:hover .thumb{outline:3px solid var(--y)}
.prose{max-width:72ch;overflow-wrap:break-word}
.prose h2{font-size:clamp(24px,2.6vw,30px);margin:1.6em 0 .5em;letter-spacing:-.01em}
.prose h3{font-size:21px;margin:1.4em 0 .4em}
.prose h4{font:700 15px Glacial,Roboto,sans-serif;color:var(--mute);margin:1.4em 0 .3em}
.prose ul,.prose ol{padding-left:1.2em;margin:0 0 1em}
.prose li{margin:.3em 0}
.prose li p{margin:0}
.prose a{overflow-wrap:anywhere}
.prose>:first-child{margin-top:0}
.toc{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.toc a{border:1px solid var(--line);border-radius:999px;padding:8px 14px;text-decoration:none;font-weight:500}
.toc a:hover{border-color:var(--ink)}
.guide{border-top:1px solid var(--line);padding-top:clamp(32px,4vw,56px);margin-top:clamp(32px,4vw,56px);display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:clamp(24px,4vw,56px)}
.guide>h2{font-size:clamp(28px,3vw,38px);position:sticky;top:96px;align-self:start}
.guide .by{display:block;color:var(--mute);font:400 15px Roboto,sans-serif;margin-top:10px;letter-spacing:0}
@media(max-width:900px){.guide{grid-template-columns:minmax(0,1fr)}.guide>h2{position:static}}
.signup{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:24px 48px;align-items:start;background:var(--y);color:#040203;border-radius:22px;padding:clamp(24px,3vw,40px);margin-bottom:56px}
.signup h3{font-size:28px;margin-bottom:6px}
.signup p{margin:0}
.signup .note{color:#3b3a35;font-size:13px;margin-top:10px}
.srow{display:flex;gap:10px;flex-wrap:wrap}
.srow input{flex:1 1 220px;min-height:48px;border-radius:999px;border:2px solid #040203;padding:0 18px;font:16px Roboto,sans-serif;background:#fff;color:#040203}
.signup .btn{background:#040203;color:var(--y);border-color:#040203}
.consent{display:flex;gap:8px;align-items:center;margin-top:12px;font-size:15px}
.consent input{width:18px;height:18px;accent-color:#040203}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
@media(max-width:900px){.signup{grid-template-columns:minmax(0,1fr)}}
.faq{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:clamp(28px,5vw,80px);align-items:start}
.faq-head{position:sticky;top:96px}
.faq-list{margin:0}
.faq-list>div{border-top:1px solid var(--line);padding:22px 0}
.faq-list>div:first-child{border-top:0;padding-top:0}
.faq-list dt{font-weight:700;font-size:21px;line-height:1.3;letter-spacing:-.01em;margin-bottom:8px}
.faq-list dd{margin:0}
@media(max-width:900px){.faq{grid-template-columns:minmax(0,1fr)}.faq-head{position:static}}
.parts{display:grid;gap:16px}
.lead-photo{object-position:50% 46%}
.pagenav{display:block;margin-left:0;font-size:15px;position:sticky;top:calc(env(safe-area-inset-top,0px) + var(--hh,65px));z-index:9;background:color-mix(in srgb,var(--bg) 94%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);margin-bottom:clamp(28px,4vw,48px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.pagenav ul{list-style:none;margin:0 auto;padding:0;max-width:1240px;display:flex;gap:4px;overflow-x:auto;scrollbar-width:none}
.pagenav ul::-webkit-scrollbar{display:none}
.pagenav a{display:block;padding:12px 12px 9px;white-space:nowrap;font-size:15px;font-weight:500;text-decoration:none;color:var(--mute);border-bottom:3px solid transparent}
.pagenav li{flex:none}
.pagenav li:first-child a{padding-left:0}
.pagenav a:hover,.pagenav a[aria-current]{color:var(--ink);border-bottom-color:var(--y)}
.pagenav~section[id]{scroll-margin-top:calc(var(--hh,65px) + 52px)}
.dark .shots img{border-color:#2a2826}
.dark .shots figcaption{color:#b4b2ab}
.dark .shots figcaption b{color:#f3f1ea}
.shots{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(16px,2.5vw,32px);margin:0}
.shots figure{margin:0}
.shots img{display:block;width:100%;height:auto;background:#fff;border:1px solid var(--line);border-radius:16px}
.shots figcaption{margin-top:12px;font-size:15px;line-height:1.5;color:var(--mute)}
.shots figcaption b{display:block;color:var(--ink);font-size:17px;margin-bottom:2px}
.shots-2{grid-template-columns:minmax(0,1fr) minmax(0,2.6fr);margin-top:clamp(28px,4vw,48px);align-items:start}
@media(max-width:860px){.shots,.shots-2{grid-template-columns:minmax(0,1fr)}.shots figure{max-width:440px}.shots-2 figure+figure{max-width:none}}
.fit{display:grid;gap:0}
.fit-row{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr) minmax(0,1fr);gap:clamp(16px,3vw,40px);padding:22px 0;border-top:1px solid var(--line)}
.fit-row h3{font-size:20px;line-height:1.25}
.fit-row .pg{display:block;color:var(--mute);font-size:14px;margin-top:4px}
.fit-row p{margin:0}
.fit-row .says{color:var(--mute)}
@media(max-width:900px){.fit-row{grid-template-columns:minmax(0,1fr);gap:8px}}
.how{list-style:none;padding:0;margin:36px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;counter-reset:h}
.how li{counter-increment:h;background:var(--bg);border-radius:20px;padding:24px;display:flex;flex-direction:column;gap:8px}
.how li::before{content:counter(h);width:36px;height:36px;border-radius:50%;background:var(--y);color:#040203;font-weight:900;display:grid;place-items:center}
.how b{font-size:20px;line-height:1.25}
.how span{flex:1}
.how em{font-style:normal;font-size:14px;color:var(--mute)}
.quote{margin:40px 0 0;padding-left:24px;border-left:6px solid var(--y);max-width:860px}
.quote blockquote{margin:0;font-size:clamp(19px,2vw,23px);line-height:1.45;font-weight:500}
.quote figcaption{margin-top:12px;color:var(--mute);font-size:15px}
@media(max-width:1000px){.how{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.how{grid-template-columns:minmax(0,1fr)}}
section[style*="background"]+.nextup,.yband+.nextup,.dark+.nextup{padding-top:clamp(48px,7vw,104px)!important}
.contact-box{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;margin-top:28px}
@media(max-width:900px){.gallery,.tiers,.next,.contact-box,.podgrid{grid-template-columns:minmax(0,1fr)}.podcover{position:static;max-width:280px}}
@media(min-width:601px) and (max-width:900px){.gallery,.next{grid-template-columns:repeat(3,minmax(0,1fr))}}
'''
css = css.replace('/* VOICE', '/* Shared styles for every page.\n   VOICE')
open(os.path.join(OUT, 'style.css'), 'w').write(css)

# ---------- shell ----------
PROGRAMS = [('creative-relief.html', 'Creative Relief gatherings'), ('pause.html', 'Pause: AI discernment for youth'),
            ('growing-community-care.html', 'Growing Community Care'), ('live-art-event.html', 'Live Art Event, Baton Rouge')]
TOP = [('toolkit.html', 'Toolkit'), ('podcast.html', 'Podcast'), ('about.html', 'About'), ('support.html', 'Support')]

def header(cur):
    cur_attr = lambda f: ' aria-current="page"' if f == cur else ''
    prog = ''.join(f'<a href="{f}"{cur_attr(f)}>{t}</a>' for f, t in PROGRAMS)
    top = ''.join(f'<a href="{f}"{cur_attr(f)}>{t}</a>' for f, t in TOP)
    on = ' data-on' if cur in [p[0] for p in PROGRAMS] else ''
    home = f'<a href="index.html"{cur_attr("index.html")}>Home</a>'
    return f'''<header>
  <div class="hd">
    <a class="brand" href="index.html"><img src="logo.png" alt=""><span>You Aren't Alone<br>Project</span></a>
    <nav aria-label="Main">{home}<details class="drop"><summary{on}>Programs</summary><div>{prog}</div></details>{top}<a class="btn y sm" href="https://givebutter.com/youarentaloneproject">Donate</a></nav>
    <details class="menu"><summary>Menu</summary><div>{home}<b>Programs</b>{prog}<b>More</b>{top}<a href="https://givebutter.com/youarentaloneproject">Donate</a></div></details>
  </div>
</header>'''

footer = fix(sec('contact'))
footer = footer.replace('href="https://luma.com/youarentalone">Creative Relief', 'href="creative-relief.html">Creative Relief')
footer = footer.replace('<footer class="band" id="contact">', '<footer class="band">')
footer = footer.replace('href="#baton-rouge">Live Art Event', 'href="live-art-event.html">Live Art Event')
footer = footer.replace('<li><a href="https://www.youarentaloneproject.com/lets-talk-about-it">Blog</a></li>',
                        '<li><a href="https://www.youarentaloneproject.com/lets-talk-about-it">Blog</a></li><li><a href="podcast.html">Podcast</a></li>')

MC_ACTION = 'https://youarentaloneproject.us15.list-manage.com/subscribe/post?u=5f62a7e67a89dbd6c883de48b&amp;id=3da76c8a18&amp;v_id=2839&amp;f_id=005891e0f0'
SIGNUP = f'''<section class="signup"><div>
  <h3>Get updates</h3><p>News on gatherings, programs and events. Unsubscribe any time.</p></div>
  <form action="{MC_ACTION}" method="post" target="_blank">
    <label for="mce-EMAIL" class="sr">Email address</label>
    <div class="srow"><input type="email" name="EMAIL" id="mce-EMAIL" placeholder="Email address" autocomplete="email" required><button class="btn" type="submit">Subscribe</button></div>
    <label class="consent"><input type="checkbox" name="gdpr[89948]" value="Y" required> Yes, send me email updates</label>
    <div aria-hidden="true" style="position:absolute;left:-5000px"><input type="text" name="b_5f62a7e67a89dbd6c883de48b_3da76c8a18" tabindex="-1" value=""></div>
    <p class="note">We use Mailchimp; by subscribing, your information is transferred to Mailchimp for processing. <a href="https://mailchimp.com/legal/terms">Mailchimp's terms</a>.</p>
  </form>
</section>'''
footer = footer.replace('<div class="wrap">', '<div class="wrap">' + SIGNUP, 1)
SCRIPT = '''<script>
{document.addEventListener('click',e=>{document.querySelectorAll('details.drop[open],details.menu[open]').forEach(d=>{if(!d.contains(e.target))d.open=false})})}
</script>'''

REWRITE = [
    (r'https?://(www\.)?youarentaloneproject\.com/s/([^"]+\.pdf)', r'files/\2'),
    (r'https?://(www\.)?youarentaloneproject\.com/resources/mental-health-in-the-lgbtq-community', 'resources.html#lgbtq'),
    (r'https?://(www\.)?youarentaloneproject\.com/resources/suicide-prevention-amp-awareness', 'resources.html#suicide-prevention'),
    (r'https?://(www\.)?youarentaloneproject\.com/resources/resources-for-poc', 'resources.html#black-community'),
    (r'https?://(www\.)?youarentaloneproject\.com/lets-talk-about-it(/ai-discernment)?', 'blog.html'),
    (r'https?://(www\.)?youarentaloneproject\.com/support-the-project', 'https://givebutter.com/youarentaloneproject'),
    (r'https?://(www\.)?youarentaloneproject\.com/contact', 'support.html#contact'),
    (r'https?://(www\.)?youarentaloneproject\.com/growing-community-care', 'growing-community-care.html'),
    (r'https?://(www\.)?youarentaloneproject\.com/live-art-program-2025', 'program-2025.html'),
    (r'https?://(www\.)?youarentaloneproject\.com/live-art-program', 'program-2024.html'),
    (r'<p style="margin-top:20px"><a href="https?://(www\.)?youarentaloneproject\.com/news-media"><b>All news and media</b></a></p>', ''),
]
def rewrite(html, fname):
    for pat, rep in REWRITE:
        html = re.sub(pat, rep, html)
    left = re.findall(r'href="(https?://(?:www\.)?youarentaloneproject\.com[^"]*)"', html)
    assert not left, (fname, left)
    return html

DESCS = {
    'index.html': "The You Aren't Alone Project creates space to talk about the mental health struggles most of us keep quiet, through art, creative expression and storytelling. In the San Francisco Bay Area and Baton Rouge.",
    'creative-relief.html': "Creative Relief gatherings: creative expression exercises and conversation as a tool for mental health, self-care and support. No art experience needed.",
    'pause.html': "Pause is an in-person program and browser extension that helps young people build AI discernment through creative expression and social-emotional learning. Now seeking Bay Area classrooms for a spring 2027 pilot.",
    'growing-community-care.html': "Growing Community Care is a proposed incubator helping community-centered mental health ideas grow into lasting programs.",
    'live-art-event.html': "In Good Company Art Gala, December 5, 2026 at The Pearl at Julia Street in Baton Rouge: an evening of art, community and collective care.",
    'toolkit.html': "Free creative exercises for mental health and wellness: feelings wheel, grounding, managing anxious thoughts, safety planning and more.",
    'podcast.html': "Along the Gravel Road Podcast: people sharing their mental health stories to inspire hope and connection.",
    'about.html': "The You Aren't Alone Project began in Baton Rouge in 2019 and now has a San Francisco Bay Area chapter. Meet our founder and board.",
    'support.html': "Donate, serve on our board, contribute resources or get in touch with the You Aren't Alone Project.",
    'resources.html': "Mental health resources: LGBTQ+ support, suicide prevention and awareness, and resources for the Black community.",
    'blog.html': "Replacing fear of the unknown (AI) with curiosity: teaching AI discernment through creativity, by Chelsea Borruano.",
    'program-2025.html': "Program and artist directory for the 2025 You Aren't Alone Live Art Event, Fragments of Us: The Art of Becoming.",
    'program-2024.html': "Program and artist directory for the 2024 You Aren't Alone Live Art Event, Echoes of Vitality.",
    '404.html': "Page not found.",
}
def page(fname, title, body, desc=''):
    desc = (desc or DESCS.get(fname, '')).replace('"', '&quot;')
    meta = (f'<meta name="description" content="{desc}">\n'
            f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n'
            f'<meta property="og:image" content="{SITE_URL}/og-image.jpg">\n<meta property="og:type" content="website">\n'
            '<link rel="icon" href="favicon.png" type="image/png">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">')
    fonts = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;900&display=swap" rel="stylesheet">\n<link rel="stylesheet" href="style.css">'
    head_extra = f'<title>{title}</title>\n' + ('<meta name="claude:viewport-fit-sides" content="cover">\n' if ARTIFACT else '') + meta + '\n' + fonts
    content = f'{header(fname)}\n<main>\n{body}\n</main>\n{footer}\n{SCRIPT}\n'
    if fname == 'index.html' and ARTIFACT:
        html = head_extra + '\n' + content
    else:
        html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{head_extra}
<style>html{{color-scheme:light dark}}body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
</head>
<body>
{content}</body>
</html>
'''
    html = rewrite(html, fname)
    open(os.path.join(OUT, fname), 'w').write(html)

def phero(title, sub, crumb=None, right=''):
    c = f'<a class="crumb" href="{crumb[0]}">{crumb[1]}</a>' if crumb else ''
    if right:
        return f'<section class="band phero"><div class="wrap split phero">\n<div>{c}<h1>{title}</h1></div>\n<div><p class="sub" style="margin-top:0">{sub}</p>{right}</div></div></section>'
    return f'<section class="band phero"><div class="wrap">{c}<h1>{title}</h1><p class="sub">{sub}</p></div></section>'

def nextup(items):
    cards = ''.join(f'<a href="{f}"><b>{t}</b><span>{d}</span></a>' for f, t, d in items)
    return f'<section class="band nextup" style="padding-top:0"><div class="wrap"><h3>Keep exploring</h3><div class="next">{cards}</div></div></section>'

# ---------- HOME ----------
home_programs = fix(sec('programs')).replace('href="https://luma.com/youarentalone">Upcoming gatherings', 'href="creative-relief.html">About Creative Relief')
br = '''<section class="band dark">
  <div class="wrap split" style="align-items:center">
    <img src="liveart.jpg" alt="Guests viewing a colorful painting at a past Live Art Event" style="aspect-ratio:3/2">
    <div>
      <p class="sub" style="margin-bottom:10px">Where it began: Baton Rouge</p>
      <h2>In Good Company Art Gala</h2>
      <p style="margin-top:16px">Our annual live art event is staying home in Baton Rouge, where this community began. Join us Saturday, December 5, 2026 at The Pearl at Julia Street for an evening of art, community and collective care.</p>
      <div class="row"><a class="btn" href="https://givebutter.com/c/ingoodcompany">Get tickets</a><a class="btn alt" href="live-art-event.html">Event details</a></div>
    </div>
  </div>
</section>'''
toolteaser = '''<section class="band">
  <div class="wrap split" style="align-items:center">
    <div><h2>I can create.</h2><p class="sub" style="margin-top:14px">Free creative exercises for anxiety, anger, grounding, identity and safety planning. You don't have to be an artist.</p></div>
    <div><div class="next" style="grid-template-columns:repeat(2,minmax(0,1fr));margin:0">
      <a href="toolkit.html"><b>Creative Wellness Toolkit</b><span>Seven printable exercises</span></a>
      <a href="podcast.html"><b>Along the Gravel Road</b><span>Stories that change the conversation</span></a>
    </div></div>
  </div>
</section>'''
page('index.html', "You Aren't Alone Project",
     fix(sec('top')).replace('<section class="band hero" id="top">', '<section class="band hero">') + '\n' + fix(sec('bay-area')) + '\n' + home_programs + '\n' + br + '\n' + toolteaser + '\n' + fix(sec('support')))

# ---------- CREATIVE RELIEF ----------
page('creative-relief.html', "Creative Relief | You Aren't Alone Project", phero(
    'Creative Relief', 'Creative expression and conversation as a tool for mental health, self-care, support and solace.', ('index.html#programs', 'Programs'),
    '<div class="row" style="margin-top:20px"><a class="btn y" href="https://luma.com/youarentalone">See upcoming gatherings</a></div>') + '''
<section class="band" style="padding-top:0"><div class="wrap"><img class="wide" src="sf.jpg" alt="People making art together around tables at a Creative Relief gathering"></div></section>
<section class="band" style="padding-top:0">
  <div class="wrap split">
    <h2>Come with a creative mindset.</h2>
    <div>
      <p>The You Aren't Alone Project is proud to offer Creative Relief Practices, designed for people of all backgrounds to engage in creative expression exercises and discussions in a safe and collaborative environment.</p>
      <p>You do not have to be a practicing artist to attend. We just ask that you come with a creative mindset and an openness to the healing power of art and connection.</p>
      <p>Subscribe to our <a href="https://luma.com/youarentalone">Luma calendar</a> to get alerts on new programs and events in the Bay Area.</p>
      <div class="row"><a class="btn" href="https://luma.com/youarentalone">Get event alerts</a><a class="btn alt" href="support.html#contact">Collaborate with us</a></div>
    </div>
  </div>
</section>
<section class="band yband">
  <div class="wrap split" style="align-items:center">
    <h2>Working with young people?</h2>
    <div><p>Our new program, Pause, brings this same creative approach into classrooms to help students build AI discernment.</p><a class="btn" href="pause.html">Learn about Pause</a></div>
  </div>
</section>
''' + nextup([('toolkit.html', 'Toolkit', 'Creative exercises to try at home'), ('growing-community-care.html', 'Growing Community Care', 'Grow your own mental health project'), ('live-art-event.html', 'Live Art Event', 'Our annual gala in Baton Rouge')]))

# Pause FAQ (added Nov 29, 2026)
PAUSE_FAQ = [
    ("Isn't the safest choice to ban AI in schools?",
     'Some districts are pausing student AI while they write new rules. Los Angeles Unified, the country\'s second-largest district, <a href="https://laist.com/news/education/lausd-students-barred-artificial-intelligence-tools">blocked generative AI on student devices</a> this school year while a board committee studies it. A pause can protect students during the school day. But students still use AI at home on their phones and laptops, so they also need habits they can carry with them. Students don\'t need to use AI themselves to take part in Pause, so the program works during a ban, and after one ends.'),
    ("Will AI stop students from learning to think for themselves?",
     'Parents and teachers in Los Angeles have <a href="https://nbclosangeles.com/news/local/lausd-disables-google-ai-overviews-reviews-google-search/3972510">raised this worry</a>: that AI answers could weaken research skills, make cheating easier and spread wrong information. We share it. Every Pause session starts with the student\'s own ideas, feelings and questions. Students practice slowing down, checking what AI tells them, and noticing when they\'d rather work it out themselves.'),
    ("Can AI companies be trusted with students' data?",
     'Families have asked <a href="https://www.edsurge.com/news/google-says-schools-cant-have-search-without-ai-some-are-finding-a-way">who designs these tools and who owns the data</a>. The Pause browser extension isn\'t tied to any AI company. It runs in the web browser on a school or family computer, and it\'s designed so schools can install it on their Chromebooks. It never stores or sends what students write. It counts only whether the tool is used and which prompts students find helpful. The AI tool a student uses keeps its own data under its own policies.'),
    ("What about students who use AI at home?",
     'A school ban only covers school devices. Researchers have pointed out an <a href="https://govtech.com/education/k-12/lausd-temporarily-bans-generative-ai-on-school-issued-devices">equity gap</a>: students with their own phones or computers can keep using AI at home, while classmates who rely on school devices can\'t learn how to use it well. That\'s why Pause includes a family night, so parents and caregivers learn the same habits their kids do.'),
    ("What should students learn about AI while it's blocked?",
     'This is still an open question for many districts. During its pause, Los Angeles Unified <a href="https://govtech.com/education/k-12/lausd-temporarily-bans-generative-ai-on-school-issued-devices">had not said what AI lessons students would get</a>, only that teachers were being trained. Pause gives students something to do in that gap: art, writing and conversation that build the judgment they\'ll need when AI is back in their hands.'),
    ("What about fake or edited pictures of real people?",
     'We\'re hearing that students use AI apps to change a classmate\'s photo or put someone\'s face on a picture they never posed for. Fake pictures spread fast and can\'t be taken back, even when they start as a joke. Pause sessions and family night talk about consent, and about what to do if it happens to you or your child. When a student asks AI to change a real person\'s picture, the browser extension asks, "Is this a real person?" When a student writes that someone made or shared a fake picture of them, it tells them it\'s not their fault, encourages them to tell an adult they trust, and links to <a href="https://takeitdown.ncmec.org/">Take It Down</a>, a free service from the National Center for Missing &amp; Exploited Children that helps get pictures removed. When students edit their own photos to change how their body or face looks, it reminds them that bodies online are often edited, or impossible in real life.'),
    ("Why does a mental health nonprofit care about AI?",
     'Many teens now turn to AI chatbots for advice and comfort, not only homework, often late at night and alone. Pause helps students notice how they feel before they reach for AI, and know when to turn to a real person instead. The browser extension shows the 988 Suicide &amp; Crisis Lifeline when a message mentions self-harm.'),
]
PAUSE_FAQ_HTML = ('<section class="band" id="faq" style="background:var(--soft)"><div class="wrap faq">'
    '<div class="faq-head"><h2>Questions we hear from schools and families</h2>'
    '<p class="sub" style="margin-top:14px">Based on the concerns raised at Los Angeles Unified\'s Generative AI Committee meetings this fall. Each answer links to news coverage of those meetings so readers can check the source.</p></div>'
    '<dl class="faq-list">' + ''.join(f'<div><dt>{q.replace("&", "&amp;")}</dt><dd>{a}</dd></div>' for q, a in PAUSE_FAQ) + '</dl></div></section>\n')

# ---------- PAUSE ----------
REPORT = 'https://www.brookings.edu/articles/redesigning-californias-education-systems-for-an-ai-world-4-moves-to-prepare-young-people-for-an-uncertain-future/'
FIT = [
    ('Resilient learners', 'p. 35',
     'A resilient learner "can use AI when it adds value, question it when it is wrong, work independently when deep thinking is required."',
     'That is the habit Pause builds: stop, think for yourself first, then decide whether AI helps.'),
    ('AI literacy beyond prompting', 'p. 54',
     'AI literacy should cover AI\'s limits, evaluating outputs and sources, its effects on thinking and relationships, and "deciding when AI adds value and when it weakens learning."',
     'Pause focuses on exactly these: checking what AI says, noticing how it makes you feel, and knowing when to work it out yourself.'),
    ('Narrow use, not wide use', 'pp. 32–35',
     'Narrow AI use, for a clear purpose with adults guiding it, enriches learning. Wide, open-ended use, including "AI friends or companions," diminishes it.',
     'Pause teaches students to pause and choose a purpose before they use AI, which is a narrow-use habit.'),
    ('Families in the conversation', 'p. 32',
     'Parents have largely been left out of school AI decisions, and much of the shortcut use happens outside school walls.',
     'Every Pause pilot includes a family night, so parents and caregivers learn the same habits their kids do.'),
    ('Built with students and educators', 'pp. 29–31, 51',
     'AI makes teachers and relationships more important, and co-creation with teachers and students "should be the norm."',
     'Our facilitators lead Pause alongside teachers and community partners, students help design it, and students don\'t need to use AI themselves to take part.'),
    ('The protection test', 'p. 52',
     'Is the use developmentally appropriate? Is student data protected? Do adults keep consequential decisions? Avoid uses that "encourage emotional dependency."',
     'The extension never stores or sends what students write, and Pause helps students notice when AI is standing in for the people in their lives.'),
    ('Funding teacher time, not just tools', 'pp. 51–52',
     'Money for tools without teacher time and training doesn\'t work.',
     'Optional teacher training lets schools keep Pause going after our facilitators finish.'),
]
fit_rows = ''.join(f'<div class="fit-row"><div><h3>{t}</h3><span class="pg">Report, {pg}</span></div><p class="says">{says}</p><p>{how}</p></div>' for t, pg, says, how in FIT)
page('pause.html', "Pause | You Aren't Alone Project", phero(
    'Pause: AI discernment for youth', 'An in-person program and browser extension that helps young people build AI discernment through creative expression and social-emotional learning.', ('index.html#programs', 'Programs'),
    '<div class="row" style="margin-top:20px"><a class="btn y" href="https://calendly.com/chelsea-borruano/30min">Book a time to talk</a><a class="btn alt" href="#fit">How Pause fits</a></div>') + f'''
<nav class="pagenav" aria-label="On this page"><ul><li><a href="#why">Why Pause</a></li><li><a href="#extension">The extension</a></li><li><a href="#how">How it works</a></li><li><a href="#families">Families</a></li><li><a href="#partners">Where it fits</a></li><li><a href="#fit">California's plans</a></li><li><a href="#schools">Spring pilot</a></li><li><a href="#faq">FAQ</a></li></ul></nav>
<script>addEventListener("DOMContentLoaded",()=>{{const h=document.querySelector("header"),r=document.documentElement,set=()=>r.style.setProperty("--hh",h.offsetHeight+"px");set();addEventListener("resize",set);const links=[...document.querySelectorAll(".pagenav a")],ul=document.querySelector(".pagenav ul");const io=new IntersectionObserver(es=>{{for(const e of es){{if(!e.isIntersecting)continue;const a=links.find(l=>l.hash==="#"+e.target.id);if(!a)continue;links.forEach(l=>l.removeAttribute("aria-current"));a.setAttribute("aria-current","location");ul.scrollTo({{left:a.offsetLeft-(ul.clientWidth-a.offsetWidth)/2}})}}}},{{rootMargin:"-35% 0px -60% 0px"}});links.forEach(l=>{{const s=document.querySelector(l.hash);if(s)io.observe(s)}})}})</script>
<section class="band" style="padding-top:0"><div class="wrap"><img class="wide lead-photo" src="pause.jpg" alt="Chelsea Borruano leading a workshop in front of a classroom, presenting a slide on the mental health continuum"></div></section>
<section class="band" id="why" style="padding-top:0">
  <div class="wrap split">
    <div>
      <h2>Why Pause</h2>
      <p class="sub" style="margin:14px 0 22px">AI discernment starts with knowing yourself: what you think, what you feel, what you need, and who you can turn to.</p>
      <p>There's a lot of fear and anxiety around AI right now, for young people and the adults around them. Pause makes it safe and comfortable to talk about. Students explore what AI is, what it's good for and where it falls short.</p>
      <p>Students' voices are often missing from the conversation about AI. Whether they use it a lot, a little or not at all, Pause asks how they want AI to fit into their lives, and puts them in the driver's seat.</p>
      <p>Even students who rarely use AI are growing up with it built into the tools they use every day and the work they'll do in the future. To help shape and steward their own futures, they need to think critically about it.</p>
      <p>AI is also just the newest of these tools. Many young people still turn to social media when they want to feel better or less alone. Pause builds discernment around all the digital tools we reach for instead of each other, and keeps the focus on human connection.</p>
    </div>
    <div class="parts">
      <div class="panel"><h3>The in-person program</h3><p style="margin:8px 0 0">Students make things together, like drawings, short scenes, writing and videos. Creating slows them down long enough to see their own thinking and talk it through with each other. Our program facilitators lead it in classrooms and community settings, and students don't need to use AI themselves to take part.</p></div>
      <div class="panel"><h3>The Pause browser extension</h3><p style="margin:8px 0 0">A short check-in that works beside the AI tools a school already approves and points students back to their own thinking and their people. Before a student asks about a decision in their own life, it says, "This one's your call." When an answer cites a study with no link, it asks, "Sounds sure. Check the receipts?"</p></div>
      <div class="panel"><h3>Privacy, built in</h3><p style="margin:8px 0 0">The extension never stores or sends what students write. It counts only whether it's used and which prompts students find helpful. The AI tool a student uses keeps its own data under its own policies.</p></div>
    </div>
  </div>
</section>
<section class="band dark" id="extension">
  <div class="wrap">
    <div class="split" style="margin-bottom:36px">
      <h2>See the extension</h2>
      <div><p class="sub">Short cards appear beside ChatGPT, Claude, Gemini and Google's AI answers.</p></div>
    </div>
    <div class="shots">
      <figure><img src="pause-ext-think-first.jpg" width="815" height="945" loading="lazy" alt="A Pause card labeled Think first. It reads: This one's your call. Take a second before you listen to a computer's answer: what do you think? Hearing another take can be helpful, but we don't want it to replace our own opinion. Under My gut says, a student has typed: I'm scared they'll be mad, but they'll see my report card anyway. Buttons: Send with my take, and Skip."><figcaption><b>Think first</b>Before asking AI about a decision in their own life, such as whether to tell their parents they're failing chemistry, students write what they think first.</figcaption></figure>
      <figure><img src="pause-ext-sounds-sure.jpg" width="815" height="945" loading="lazy" alt="A Pause card labeled Sounds sure. Check the receipts? It reads: This has a specific study, number or source, but no link. AI sometimes makes up stats and studies and says them like facts. Sounding confident and being correct are two different things. Buttons: Search it myself, Ask for the source, and It's fine."><figcaption><b>Sounds sure</b>When an answer cites a study or statistic with no link, Pause highlights it and asks students to check it.</figcaption></figure>
      <figure><img src="pause-ext-their-side.jpg" width="815" height="945" loading="lazy" alt="A Pause card labeled Their side. It reads: The AI only heard your side, and AI tends to agree with whoever is talking to it. Want help seeing how this might look to them? Then try the answer on someone who knows you both. Buttons: Help me see their side, How could I repair this?, and Not now."><figcaption><b>Their side</b>After a student vents about a friend, Pause asks how it might look to the friend, then points them back to the people who know them both.</figcaption></figure>
    </div>
    <div class="shots shots-2">
      <figure><img src="pause-ext-popup.jpg" width="640" height="885" loading="lazy" alt="The Pause toolbar popup. A sticker book shows 4 of 8 stickers earned: My take, Receipts, Both sides and Checked in."><figcaption><b>Sticker book</b>Students earn stickers for the habits they practice. Their counts stay on their own device, and they choose whether to share them.</figcaption></figure>
      <figure><img src="pause-ext-experiments.jpg" width="1800" height="1012" loading="lazy" alt="The Pause Quick experiments page, titled Test your AI. Takes about a minute each. It shows a grid of short activities, like The hype test, Reframe it and Receipts check, students can try with any AI tool, each with buttons to try it in ChatGPT, Claude or Gemini."><figcaption><b>Quick experiments</b>Short activities students can try with any AI tool, on their own or in class, to see how it responds to the way they ask.</figcaption></figure>
    </div>
  </div>
</section>
<section class="band" id="how" style="background:var(--soft)">
  <div class="wrap">
    <div class="split">
      <h2>How Pause works: start with what it means to be human</h2>
      <div><p class="sub">Pause is grounded in social-emotional learning. Before students decide what role AI should play in their lives, they explore what they value and what makes us human.</p>
      <p>Once students understand that, they can see more clearly where AI helps, where it falls short and where it should step aside for people.</p></div>
    </div>
    <ol class="how">
      <li><b>Know yourself</b><span>Students notice their own thoughts, feelings and needs, and practice slowing down before they reach for a screen.</span><em>Self-awareness, self-management</em></li>
      <li><b>Name what matters</b><span>Through art, writing and conversation, students explore what they value and what makes us human, like relationships, creativity and caring for each other.</span><em>Social awareness</em></li>
      <li><b>Look at AI through those values</b><span>Students explore how AI works, where it supports what they care about, where it gets in the way, and how other digital tools like social media fit in.</span><em>Critical thinking</em></li>
      <li><b>Decide and connect</b><span>Students decide for themselves how they want to use AI, and practice turning to each other and the people in their lives.</span><em>Responsible decision-making, relationship skills</em></li>
    </ol>
    <figure class="quote">
      <blockquote>"Students, parents and staff were interested in exploring more ideas and developing guidance for AI use. We recognized that before we develop this, there was work that needed to be done in developing our key beliefs around AI."</blockquote>
      <figcaption>Grace Choi, curriculum and instruction coordinator, Los Altos School District. Students helped write the district's AI philosophy, which says AI "is not a substitute for human thought, judgment or creativity." (<a href="https://www.losaltosonline.com/schools/students-are-the-brains-behind-lasd-s-ai-philosophy/article_506d356f-3170-4ad1-ba9f-e27af90e7f43.html">Los Altos Town Crier</a>, Nov. 25, 2025)</figcaption>
    </figure>
  </div>
</section>
<section class="band yband" id="families">
  <div class="wrap split" style="align-items:center">
    <h2>Families are part of Pause.</h2>
    <div><p>Much of students' AI use happens at home. Every Pause pilot includes a family night where students share what they made and families get conversation starters for talking about AI at home.</p>
    <p style="margin:0">We don't offer monitoring or chat transcripts. We believe young people build better judgment when they're trusted to practice it, with caring adults close by.</p></div>
  </div>
</section>
<section class="band" id="partners">
  <div class="wrap split">
    <div><h2>Built with schools and communities, not for them</h2>
      <p class="sub" style="margin-top:14px">We're still building the curriculum, and we want to shape the format with the schools, community groups and partners who use it.</p></div>
    <div>
      <p>Pause can run with community groups as well as schools. In schools, it isn't meant to be one more standalone program. It's designed to fit into work schools already do:</p>
      <ul class="ticks" style="margin-bottom:20px">
        <li>Advisory, health or history-social science class</li>
        <li>Social-emotional learning and community schools work</li>
        <li>AI literacy, which <a href="https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202320240AB2876">AB 2876</a> asks the state to add to math, science and history-social science frameworks</li>
        <li>California's Portrait of a Learner, especially critical thinker and problem solver, empowered learner, effective communicator and productive collaborator</li>
      </ul>
      <p>Pause also builds what the state's AI conversation often leaves out: judgment, self-regulation, relationships and agency.</p>
    </div>
  </div>
</section>
<section class="band" id="fit" style="background:var(--soft)">
  <div class="wrap">
    <div class="split" style="margin-bottom:36px">
      <h2>How Pause fits California's plans for AI in schools</h2>
      <div><p class="sub">In November 2026, the Brookings Institution's Center for Universal Education published <a href="{REPORT}"><i>Redesigning California's Education Systems for an AI World</i></a>, a roadmap for state and district leaders.</p>
      <p>Here is what the report recommends, and where Pause stands.</p></div>
    </div>
    <div class="fit">{fit_rows}</div>
  </div>
</section>
<section class="band" id="schools">
  <div class="wrap split">
    <div>
      <h2>For schools: spring 2027 design-partner pilot</h2>
      <p style="margin-top:16px">We're looking for one or two Bay Area classrooms. Our program facilitators lead the in-person sessions. A pilot runs for one semester and includes those sessions, the browser extension and a family night, with optional teacher training so your school can keep Pause going after we finish. We'll work out the number and format of sessions with you. Pilots are $2,500 per class.</p>
      <p>We'll help you find the funds, from teacher grants and existing SEL budgets to California's $1 billion a year in ongoing community schools funding and the one-time $5 billion Student Support and Professional Development Discretionary Block Grant (<a href="{REPORT}">Brookings</a>, p. 45).</p>
      <p>We ask for a curious teacher or staff partner, honest feedback, short anonymous surveys at the start and end, and a few students who want to help design it.</p>
      <p>Run a youth or community program? Pause can work there too. Get in touch and we'll talk through what fits your group.</p>
      <div class="row"><a class="btn" href="https://calendly.com/chelsea-borruano/30min">Book a time to talk</a><a class="btn alt" href="mailto:chelsea@youarentaloneproject.com?subject=Pause">Email Chelsea</a></div>
      <p class="note" style="margin-top:16px">Questions? Reach Chelsea Borruano, founder and executive director, at <a href="mailto:chelsea@youarentaloneproject.com?subject=Pause">chelsea@youarentaloneproject.com</a>.</p>
    </div>
    <div class="panel">
      <h3>Evidence and impact</h3>
      <p style="margin-top:8px">The report's test for any AI tool is "whether capability remains when the tool is set aside" (p. 43). Usage alone isn't impact.</p>
      <p style="margin:0">Is there credible evidence yet that Pause works? Not yet. That's what the pilot is for, and we'll share what we learn.</p>
    </div>
  </div>
</section>
''' + PAUSE_FAQ_HTML + nextup([('creative-relief.html', 'Creative Relief', 'Gatherings for adults in the Bay'), ('toolkit.html', 'Toolkit', 'Exercises like the ones Pause uses'), ('about.html', 'About us', 'Who runs the project')]))

# ---------- INCUBATOR ----------
inc = fix(sec('incubator')).replace('<section class="band" id="incubator">', '<section class="band" style="padding-top:0">')
inc = re.sub(r'<div class="split">.*?</div>\n    </div>\n', '', inc, count=1, flags=re.S)
inc = inc.replace('<div class="offers">', '<h2>What the incubator would offer</h2>\n    <div class="offers">')
inc = re.sub(r'<div class="panel" style="margin-top:32px.*?</div>\n', '', inc, flags=re.S)
page('growing-community-care.html', "Growing Community Care | You Aren't Alone Project", phero(
    'Growing Community Care', 'A community mental health project incubator.', ('index.html#programs', 'Programs'),
    '<p style="margin-top:16px">Some of the most meaningful approaches to mental health begin with people who recognize a need in their communities and have an idea for how to respond. But turning an idea into a sustained program requires funding, practical systems, supportive relationships and time.</p>') + '''
<section class="band" style="padding-top:0"><div class="wrap"><img class="wide" src="incub.jpg" alt="An audience seated in a brick-walled room listening to a speaker"></div></section>
<section class="band" style="padding-top:0"><div class="wrap split"><h2>Helping ideas take root</h2><p class="sub">Growing Community Care is a proposed YAAP incubator. We aim to support community-centered mental health initiatives, including clinical and nonclinical models, with the resources and relationships needed to move from ideas to sustainable practice.</p></div></section>
''' + inc + '''
<section class="band" style="background:var(--soft)">
  <div class="wrap split">
    <div><h2>Who we hope to support</h2>
      <p style="margin-top:16px">Individuals, mental health professionals, emerging initiatives and small organizations developing accessible, community-centered approaches to mental health. Examples include community-based counseling, peer support, creative expression, emotional learning, belonging initiatives, and culturally responsive programs that connect clinical care with community support.</p>
      <p>We are particularly interested in projects informed by lived experience and shaped with the communities they serve.</p>
      <p class="note">Clinical initiatives must meet applicable licensing, insurance, privacy and safeguarding requirements; incubation does not automatically confer fiscal sponsorship eligibility.</p></div>
    <div class="panel" id="interest" style="background:var(--bg)"><h3>Expression of interest</h3><p style="margin-top:8px">Email us about your idea and what support you need right now. We'll be in touch to explore how YAAP can help.</p>
      <p style="overflow-wrap:anywhere"><b>chelsea@youarentaloneproject.com</b></p>
      <a class="btn" href="mailto:chelsea@youarentaloneproject.com?subject=Growing%20Community%20Care%20interest">Email us</a></div>
  </div>
</section>
''' + nextup([('support.html', 'Support', 'Give, serve or contribute'), ('creative-relief.html', 'Creative Relief', 'Gatherings in the Bay'), ('about.html', 'About us', 'Our story and board')]))

# ---------- LIVE ART ----------
page('live-art-event.html', "Live Art Event | You Aren't Alone Project", '''<section class="band dark phero">
  <div class="wrap split" style="align-items:end">
    <div><a class="crumb" href="index.html" style="color:#b4b2ab">Programs</a><p class="sub" style="margin-bottom:10px">The Pearl × You Aren't Alone Project present</p><h1>In Good Company Art Gala</h1></div>
    <div>
      <dl class="facts" style="margin-top:0">
        <dt>When</dt><dd>Saturday, December 5, 2026</dd>
        <dt>Where</dt><dd>The Pearl at Julia Street, 1439 Julia Street, Baton Rouge, LA</dd>
        <dt>Featuring</dt><dd><i>The Last Session</i></dd>
        <dt>Dress</dt><dd>Semi-formal</dd>
      </dl>
      <div class="row"><a class="btn" href="https://givebutter.com/c/ingoodcompany">Get tickets</a></div>
    </div>
  </div>
</section>
<section class="band dark" style="padding-top:0">
  <div class="wrap">
    <img class="wide" src="liveart.jpg" alt="Guests viewing a colorful painting at a past Live Art Event">
    <div class="split" style="margin-top:56px">
      <h2>Staying right here at home.</h2>
      <div>
        <p>This year You Aren't Alone Project started a new chapter, moving some of our work to San Francisco, where we'll keep building spaces for the conversations most of us keep quiet. Growth like this is exciting, and it's also tender. Baton Rouge is where this community began. It's where so many of you first showed up, shared your stories, and reminded each other that it's okay to not be okay.</p>
        <p>IN GOOD COMPANY is an evening of art, community and collective care. <i>The Last Session</i> is a curated exhibition exploring healing as an ongoing practice. The gala brings together visual art, live artistic performances, an art auction, passed hors d'oeuvres, cocktails and meaningful conversation.</p>
      </div>
    </div>
    <div class="tiers">
      <div><h3>General admission</h3><ul class="ticks">
        <li>Access to <i>The Last Session</i> exhibition</li><li>Live artistic experiences</li><li>Passed hors d'oeuvres</li><li>Complimentary wine and nonalcoholic beverages</li><li>Access to the art auction</li><li>Signature cocktails based on ticket selection</li></ul></div>
      <div style="background:var(--y);color:#040203;border-color:var(--y)"><h3>VIP: The Preview</h3><p style="margin:6px 0 0">An intimate, early-access experience before the gala opens to the public.</p><ul class="ticks">
        <li>Exclusive live band performance at the VIP reception</li><li>Early access to the exhibition and art auction</li><li>Meet the participating artists</li><li>Two signature cocktails</li><li>A limited-edition Pearl print</li><li>All general admission inclusions</li></ul></div>
    </div>
    <div class="split" style="margin-top:56px">
      <div><p>Proceeds from IN GOOD COMPANY will be reinvested into The Pearl at Julia Street, supporting its continued development as a cultural space that uses art to foster healing, connection and community care.</p>
      <p>By supporting this gala, you're helping us create a space where art becomes a bridge to healing for our community.</p></div>
      <div><h3 style="font-size:32px">Come as you are. Leave in good company.</h3><div class="row" style="margin-top:20px"><a class="btn" href="https://givebutter.com/c/ingoodcompany">Get tickets</a></div></div>
    </div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <h2>Past events and artist directories</h2>
    <div class="gallery">
      <img src="gather.jpg" alt="A crowd gathered at a past Live Art Event">
      <img src="who1.jpg" alt="Performers embracing on stage">
      <img src="liveart.jpg" alt="Guests viewing art">
    </div>
    <div class="row" style="margin-top:24px">
      <a class="btn alt" href="https://www.youarentaloneproject.com/live-art-program-2025">2025 artists</a><a class="btn alt" href="https://www.youarentaloneproject.com/live-art-program">2024 artists</a><a class="btn alt" href="https://www.youarentaloneproject.com/s/2023-Program.pdf">2023 artists</a><a class="btn alt" href="https://www.youarentaloneproject.com/s/Artist-Directory-2.pdf">2022 artists</a>
    </div>
    <div class="panel" style="margin-top:40px;display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between">
      <p style="margin:0"><b>Interested in being part of future events?</b> Let us know and someone from our team will be in touch.</p>
      <a class="btn" href="support.html#contact">Get in touch</a>
    </div>
  </div>
</section>
''')

# ---------- TOOLKIT ----------
tk = fix(sec('toolkit')).replace('<section class="band" id="toolkit">', '<section class="band" style="padding-top:0">')
tk = re.sub(r'<div class="split">.*?</div>\n    </div>\n', '', tk, count=1, flags=re.S)
tk = tk.replace('<div class="tools">', '<h2>Exercises to download</h2>\n    <div class="tools">')
tk = tk.replace('<a href="toolkit.html#resources"><i></i>More resources</a>', '')
TK = [('emotions-wheel','tk-wheel','Understanding emotions with the Feelings Wheel','Put a name to what you feel.'),
      ('CBT','tk-cbt','Managing anxious thoughts','Use the cognitive triangle to check a thought.'),
      ('calming','tk-calming','Grounding to reduce panic and anxiety','The 5-4-3-2-1 calming exercise.'),
      ('book','tk-book','Creative exploration and identity','Design your book cover and write the first paragraph of your story.'),
      ('emotions-thermometer','tk-thermometer','Anger management exercise','Rate how you feel and match it to a way to cope.'),
      ('Safety-planning','tk-safety','Please Stay: suicide safety plan','Plan who to reach and what to say when things feel heavy.'),
      ('mandela','tk-mandala','Coloring for calm and focus','A mandala to color, slowly.')]
cards=''.join(f'<a class="tkcard" href="https://www.youarentaloneproject.com/s/{p}.pdf"><img src="{i}.jpg" alt="Preview of the {t} worksheet"><b>{t}</b><span>{d}</span><em>Download PDF</em></a>' for p,i,t,d in TK)
tk = re.sub(r'<div class="tools">.*?</div>', '<div class="tkgrid">'+cards+'</div>', tk, flags=re.S)
page('toolkit.html', "Creative Wellness Toolkit | You Aren't Alone Project", phero(
    'I can create.', "Creative resources and activities for mental health and wellness. You don't have to be an artist to create.", None,
    '<p style="margin-top:16px">To create is to bring something into existence that wasn\'t there before. As long as humanity has existed, we have been creators. In a world that often feels overrun with bad vibes, choosing to improve your mental health and find joy is a revolutionary act.</p>') + '''
<section class="band" style="padding-top:0"><div class="wrap"><img class="tkbanner" src="tk-banner.jpg" alt="I Can Create: You Aren't Alone Project toolkit artwork"></div></section>
<section class="band yband" style="margin-bottom:clamp(48px,7vw,104px)">
  <div class="wrap split">
    <h2>Why it works</h2>
    <div><p>According to the <a href="https://www.acrm.org/">American Congress of Rehabilitation Medicine</a>, creating or experiencing art can increase serotonin, activate pleasure centers and support flexible thinking patterns that carry into everyday life. Other studies show that 45 minutes of art can lower stress hormones.</p>
    <p style="margin:0">Anger, depression and anxiety can make you feel trapped, but remember, you can always create a way out.</p></div>
  </div>
</section>
''' + tk + '''
<section class="band" id="resources" style="background:var(--soft)">
  <div class="wrap">
    <h2>Resources</h2>
    <div class="news">
      <a href="https://www.youarentaloneproject.com/resources/mental-health-in-the-lgbtq-community"><small>Guide</small><b>Mental health in the LGBTQ+ community</b></a>
      <a href="https://www.youarentaloneproject.com/resources/suicide-prevention-amp-awareness"><small>Guide</small><b>Suicide prevention and awareness</b><span class="note">Understanding suicide and mental health is an important way to help others in crisis and change the conversation.</span></a>
      <a href="https://www.youarentaloneproject.com/resources/resources-for-poc"><small>Guide</small><b>Resources for the Black community</b></a>
    </div>
    <p style="margin-top:28px"><b>Educators:</b> Pause uses creative exercises like these to help students notice what they think and feel before they turn to AI. <a href="pause.html">Learn more</a></p>
  </div>
</section>
''')

# ---------- PODCAST ----------
PL = "https://www.youtube.com/playlist?list=PL_8FyXHTG45Pc2IctdVA1OF3P8RCOrdbt"
EPS = [("psxHcrJyM4c", "Ceisha James-Hayes on Healing Generational Trauma"),
       ("zSeYejRbIhM", "Embracing Holistic Wellness & Challenging Diet Culture with Amy Cimo")]
def vcard(vid, title, href, label="Watch on YouTube"):
    return f'<a class="vcard" href="{href}"><span class="thumb"><img src="yt-{vid}.jpg" alt=""><i aria-hidden="true"></i></span><b>{title.replace("&","&amp;")}</b><em>{label}</em></a>'
vids = ''.join(vcard(v, t, f"https://www.youtube.com/watch?v={v}&list=PL_8FyXHTG45Pc2IctdVA1OF3P8RCOrdbt") for v, t in EPS)
if not ARTIFACT:
    def embed(src, title):
        return f'<div class="vcard"><span class="thumb"><iframe src="{src}" title="{title.replace("&","&amp;")}" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></span><b>{title.replace("&","&amp;")}</b></div>'
    vids = ''.join(embed(f"https://www.youtube-nocookie.com/embed/{v}", t) for v, t in EPS)
    vids += embed("https://www.youtube-nocookie.com/embed/videoseries?list=PL_8FyXHTG45Pc2IctdVA1OF3P8RCOrdbt", "Along the Gravel Road: the full playlist")
vids += vcard("28LUNLJizag", "Along the Gravel Road: the full playlist", PL, "View all episodes")
page('podcast.html', "Podcast | You Aren't Alone Project", phero(
    'Along the Gravel Road Podcast', 'Changing the conversation around mental health.', None,
    f'<p style="margin-top:16px">Welcome to the Along the Gravel Road Podcast. Our goal is to provide a safe platform for people to share their stories and inspire a sense of hope and connection.</p><div class="row"><a class="btn y" href="{PL}">Watch the full playlist</a></div>') + f'''
<section class="band" style="padding-top:0">
  <div class="wrap">
    <div class="panel"><p style="margin:0"><b>Trigger warning:</b> some topics discussed in these episodes may be difficult for listeners to hear. If you are feeling triggered by a topic, we encourage you to listen when you are in a better space, or with someone you trust.</p></div>
    <div class="podgrid">
      <img class="podcover" src="podcast-cover.jpg" alt="Along the Gravel Road podcast cover art">
      <div><h2>Episodes</h2><div class="vgrid">{vids}</div></div>
    </div>
  </div>
</section>
''' + nextup([('toolkit.html', 'Toolkit', 'Creative exercises to try'), ('about.html', 'About us', 'Our story and team'), ('creative-relief.html', 'Creative Relief', 'Gather with us in the Bay')]))

# ---------- ABOUT ----------
ab = fix(sec('about')).replace('<section class="band" id="about">', '<section class="band" style="padding-top:0">')
ab = re.sub(r'<div class="split" style="margin-bottom:56px">.*?</div>\n    </div>\n', '', ab, count=1, flags=re.S)
ab = ab.replace('<div class="team">', '<h2 style="margin-bottom:32px">Meet the founder</h2>\n    <div class="team">')
ab = ab.replace('<p>"Healing is', '<p>"Healing is').replace("when I was younger.\"</p>", "when I was younger.\"</p>\n        <p>Chelsea earned her Master's in Mental Health Counseling from NYU and uses that training to shape the project's workshops and community events.</p>")
ab = ab.replace('<h3 style="margin-top:64px">In the news</h3>', '<h2 style="margin-top:80px">In the news</h2>')
extra_news = '''
      <a href="https://www.inregister.com/culture/jonathan-grimes-arts-council"><small>inRegister · Sep 2024</small><b>YAAP quoted: Jonathan Grimes is set to lead the Arts Council into a new era</b></a>
      <a href="https://www.brproud.com/news/local-news/you-arent-alone-project-hosts-meaningful-conversations-about-mental-health-over-coffee/"><small>BRProud · Oct 2022</small><b>You Aren't Alone Project hosts meaningful conversations about mental health over coffee</b></a>
      <a href="https://www.nola.com/louisiana_inspired/article_3ee8e372-3536-11ed-819d-c7ec8e4e22b4.html"><small>NOLA.com · Sep 2022</small><b>Opportunities near you: ways to volunteer in Acadiana, Baton Rouge and New Orleans</b></a>
    </div>'''
ab = ab.replace('</b></a>\n    </div>', '</b></a>' + extra_news, 1)
page('about.html', "About | You Aren't Alone Project", phero(
    'Who we are', "We create space to talk about the mental health struggles most of us keep quiet.", None,
    "<p style=\"margin-top:16px\">Through art, creative expression and storytelling, people find words for what they're carrying and learn they aren't the only one.</p>") + '''
<section class="band" style="padding-top:0"><div class="wrap"><div class="mosaic" style="margin-top:0"><img class="m1" src="who2.jpg" alt="A circle of people sharing and writing together at a workshop"><img src="who1.jpg" alt="Performers embracing on stage at the Live Art Event"><img src="gather.jpg" alt="A crowd gathered at a You Aren't Alone Project event"></div>
<div class="split">
  <h2>From Baton Rouge to the Bay</h2>
  <div>
    <p>The You Aren't Alone Project began in Baton Rouge, Louisiana in 2019. Over the years our community has gathered through creative workshops, retreats and our annual Live Art Event, where artists share their mental health stories through visual and performance art. In 2026 we began building a San Francisco Bay Area chapter, starting with small gatherings and listening to what people here need.</p>
    <p>As our community grows, so does our work. Young people are now turning to AI for advice and comfort, so we created <a href="pause.html">Pause</a>, an AI discernment program that uses creative expression and social-emotional learning to help students stay connected to their own thinking, their feelings and the people around them. And because some of the best ideas for mental health support come from people who see a need in their own communities, we're exploring <a href="growing-community-care.html">Growing Community Care</a>, an incubator to help those ideas grow into lasting programs.</p>
  </div>
</div></div></section>
''' + ab)

# ---------- SUPPORT ----------
sp = fix(sec('support')).replace('<section class="band yband" id="support">', '<section class="band yband" id="give">')
sp = sp.replace('<h2>Help us grow in the Bay.</h2>', '<h2>Ways to help</h2>')
sp = sp.replace('href="support.html#give">Donate</a>', 'href="https://givebutter.com/youarentaloneproject">Donate</a>')
sp = sp.replace('href="support.html#contact">Get in touch', 'href="#contact">Get in touch')
page('support.html', "Support | You Aren't Alone Project", phero(
    'Support the project', 'Donate, attend events and programs, and spread the word.', None,
    '<p style="margin-top:16px">You Aren\'t Alone Project is a 501(c)(3) nonprofit. <a href="https://www.youarentaloneproject.com/s/yaap_letter_of_determination.pdf">View our determination letter</a>.</p>') + '\n' + sp + '''
<section class="band" id="contact">
  <div class="wrap split">
    <div><h2>Contact us</h2><p class="sub" style="margin-top:14px">Want to collaborate on a program or event, contribute to our resource bank or blog, or share your story? We'd love to hear from you.</p></div>
    <div>
      <div class="contact-box" style="margin-top:0">
        <div class="panel"><h3>Email</h3><p style="margin:8px 0 0;overflow-wrap:anywhere">chelsea@youarentaloneproject.com</p></div>
        <div class="panel"><h3>Events</h3><p style="margin:8px 0 0">Follow our <a href="https://luma.com/youarentalone">Luma calendar</a> for Bay Area gatherings.</p></div>
      </div>
      <p style="margin-top:20px">Have an idea for mental health support in your community? <a href="growing-community-care.html">Growing Community Care</a> is an incubator we're exploring to help projects like yours grow.</p>
      <div class="row"><a class="btn" href="https://www.youarentaloneproject.com/contact">Open the contact form</a><a class="btn alt" href="mailto:chelsea@youarentaloneproject.com">Email Chelsea</a></div>
    </div>
  </div>
</section>
''')

# ---------- RESOURCES ----------
conv = lambda n: open(os.path.join(D, f'conv-{n}.html')).read()
GUIDES = [('lgbtq', 'Mental health in the LGBTQ+ community', 'Sarah Brown', 'res-lgbtq'),
          ('suicide-prevention', 'Suicide prevention and awareness', 'Chelsea Borruano', 'res-suicide'),
          ('black-community', 'Resources for the Black community', 'Chelsea Borruano', 'res-poc')]
toc = ''.join(f'<a href="#{i}">{t}</a>' for i, t, a, c in GUIDES)
guides = ''.join(f'<section class="guide" id="{i}"><h2>{t}<span class="by">By {a}</span></h2><div class="prose">{conv(c)}</div></section>' for i, t, a, c in GUIDES)
page('resources.html', "Resources | You Aren't Alone Project", f"""<section class="band phero"><div class="wrap"><a class="crumb" href="toolkit.html">Toolkit</a><h1>Resources</h1>
<p class="sub">Hotlines, directories and guides for finding support. If you're in crisis, call or text 988 any time.</p><nav class="toc" aria-label="Guides">{toc}</nav></div></section>
<section class="band" style="padding-top:0"><div class="wrap" style="margin-top:-40px">{guides}</div></section>
""" + nextup([('toolkit.html', 'Toolkit', 'Creative exercises to download'), ('blog.html', 'Blog', 'Let\'s talk about it'), ('support.html#contact', 'Contribute', 'Suggest a resource')]))

# ---------- BLOG ----------
page('blog.html', "Blog | You Aren't Alone Project", """<section class="band phero"><div class="wrap"><a class="crumb" href="about.html">Let's talk about it</a>
<h1 style="max-width:20ch">Replacing fear of the unknown (AI) with curiosity</h1><p class="sub">Teaching AI discernment through creativity. By Chelsea Borruano, November 29, 2026.</p></div></section>
<section class="band" style="padding-top:0"><div class="wrap"><article class="prose">""" + conv('blog-ai') + """</article></div></section>
""" + nextup([('pause.html', 'Pause', 'The program this post describes'), ('toolkit.html', 'Toolkit', 'Creative exercises to try'), ('support.html#contact', 'Get in touch', 'Talk with us about AI and youth')]))

# ---------- PAST PROGRAMS ----------
def strip_title(h):
    h = re.sub(r'^\s*<h4>Welcome</h4>\s*<h2>(<strong>)?\d{4} You Aren’t Alone Live Art Event(</strong>)?</h2>\s*', '', h)
    h = re.sub(r'<a href="https://givebutter.com/youarentaloneproject">\s*donate\s*</a>\s*', '', h)
    h = re.sub(r'<h2><a href="[^"]*"><strong>(View the Auction|Submit your photos &amp; Videos)</strong></a></h2>\s*', '', h)
    return h
for yr, title in [('2025', 'Fragments of Us: The Art of Becoming'), ('2024', 'Echoes of Vitality')]:
    body = strip_title(conv(f'prog-{yr}'))
    if yr == '2025':
        body = re.sub(r'^\s*<h2>Fragments of Us: <em>The Art of Becoming</em></h2>\s*', '', body)
    page(f'program-{yr}.html', f"{yr} Live Art Event program | You Aren't Alone Project", f"""<section class="band dark phero"><div class="wrap"><a class="crumb" href="live-art-event.html" style="color:#b4b2ab">Live Art Event</a>
<p class="sub" style="margin-bottom:10px">{yr} You Aren't Alone Live Art Event</p><h1>{title}</h1><p class="sub">Event program and artist directory.</p></div></section>
<section class="band"><div class="wrap"><article class="prose">{body}</article></div></section>
""" + nextup([('live-art-event.html', 'This year\'s gala', 'In Good Company, December 5, 2026'), ('program-2024.html' if yr == '2025' else 'program-2025.html', ('2024' if yr == '2025' else '2025') + ' program', 'Another year of artists'), ('about.html', 'About us', 'Our story and team')]))

# ---------- 404 ----------
page('404.html', "Page not found | You Aren't Alone Project", """<section class="band phero"><div class="wrap split phero"><div><h1>We couldn't find that page.</h1></div>
<div><p class="sub" style="margin-top:0">It may have moved when we rebuilt our website.</p><div class="row" style="margin-top:20px"><a class="btn y" href="index.html">Go to the home page</a><a class="btn alt" href="support.html#contact">Contact us</a></div></div></div></section>""")

# ---------- redirects from old Squarespace URLs (Netlify / Cloudflare Pages format) ----------
REDIRECTS = {
    '/about': '/about.html', '/who-we-are': '/about.html', '/meet-the-team': '/about.html', '/news-media': '/about.html',
    '/news-media/*': '/about.html', '/programs-events': '/', '/creativerelief': '/creative-relief.html',
    '/ai-discernment-for-youth': '/pause.html', '/growing-community-care': '/growing-community-care.html',
    '/live-art-event': '/live-art-event.html', '/live-art-program-2025': '/program-2025.html', '/live-art-program': '/program-2024.html',
    '/toolkit': '/toolkit.html', '/podcast': '/podcast.html', '/resources': '/resources.html',
    '/resources/mental-health-in-the-lgbtq-community': '/resources.html#lgbtq',
    '/resources/suicide-prevention-amp-awareness': '/resources.html#suicide-prevention',
    '/resources/resources-for-poc': '/resources.html#black-community', '/resources/*': '/resources.html',
    '/lets-talk-about-it': '/blog.html', '/lets-talk-about-it/*': '/blog.html', '/blog/*': '/blog.html',
    '/support-the-project': '/support.html', '/contact': '/support.html#contact',
    '/s/:file': '/files/:file',
}
open(os.path.join(OUT, '_redirects'), 'w').write(''.join(f'{a}  {b}  301\n' for a, b in REDIRECTS.items()))

print('built')
