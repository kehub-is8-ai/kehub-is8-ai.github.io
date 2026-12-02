"""Build portable static pages using only the Python standard library."""
from datetime import date
from html import escape
import json
from pathlib import Path
import re
import shutil
from urllib.parse import urlsplit
from artwork import draw_assets

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dist'
HUB = 'https://www.kehubmaths.org.uk/'
NEWSLETTER = HUB + 'newsfeed-sign-up-consent/'
UKRI = 'https://www.ukri.org/publications/ukri-artificial-intelligence-research-and-innovation-strategic-framework/'
GOV = 'https://www.gov.uk/government/publications/industrial-strategy/industrial-strategy-sector-definitions-list'
MAIL = 'mailto:kehub@bristol.ac.uk?subject=IS-8%20AI%20community'
LINKS = [('about','Our remit'),('team','Team'),('priorities','AI priorities'),('events','Events'),('news','News'),('join','Mailing list')]
TEAM = {
    'Academics': [
        ('Leonid Bogachev', 'University of Leeds · 4-Xtra Technologies',
         'Probabilistic combinatorics and statistics.',
         'https://eps.leeds.ac.uk/maths/staff/4008/professor-leonid-bogachev'),
        ('Nursen Aydin', 'Warwick Business School',
         'Operational research and machine learning for optimisation.',
         'https://www.wbs.ac.uk/about/person/nursen-aydin'),
        ('Luca Zanetti', 'University of Bath',
         'Algorithms for graphs and networks.',
         'https://researchportal.bath.ac.uk/en/persons/luca-zanetti/'),
        ('Andrew Duncan', 'Imperial College London · Bessemer AI',
         'Statistical machine learning.',
         'https://profiles.imperial.ac.uk/a.duncan'),
    ],
    'Business': [
        ('Milad Mirzaei', 'Metal Assemblies',
         'Predictive analytics for production planning and maintenance.',
         'https://uk.linkedin.com/in/milad-mirzaei-9ab54017a'),
        ('Jeremy Bradley', 'Cambridge Spark · Fellow of the Academy for the Mathematical Sciences',
         'Mentors executives on AI projects.',
         'https://uk.linkedin.com/in/jeremy-bradley'),
        ('Giles Pavey', 'Holistic AI',
         'Data science and AI assurance.',
         'https://uk.linkedin.com/in/giles-pavey-924426'),
    ],
    'KE Hub': [
        ('Diwei Zhou', 'Loughborough University',
         'Co-leads the KE Hub AI working group and advises BridgeAI on statistics and AI.',
         'https://www.lboro.ac.uk/departments/maths/staff/diwei-zhou/'),
    ],
}
EVENTS = [
    ('discussion', 'January 2027', 'Community discussion', 'Online · Proposed', 'Bring an AI problem from your organisation, or a mathematical approach you think the community should know about. The proposed online session is open to the UK mathematical sciences community and will help shape the March sandpit.'),
    ('sandpit', 'March 2027', 'Mathematics and AI sandpit', 'Workshop · In planning', 'We aim to hold the sandpit by 31 March. The proposed format brings people who own a practical AI challenge together with mathematical scientists to develop a challenge statement, identify partners and outline a joint project. The team will write up the challenges and project ideas in a position paper after the workshop. The date, venue and arrangements for participation are to be confirmed.'),
]
PRIORITIES = [
    ('Foundations of AI', 'How can an AI system explain a decision, work within a limited compute budget or recognise when a person needs to intervene?', 'Optimisation and numerical analysis can help a partner reduce compute use while measuring the effect on accuracy.'),
    ('AI for research', 'How can scientists use AI to plan experiments and make predictions they can test?', 'A materials team could work with statisticians on experimental design to choose its next measurements.'),
    ('Skills and talent', 'Which mathematical skills do people need to develop, evaluate and use AI in their work?', 'Partners can bring real datasets and decisions into doctoral projects, placements and short courses.'),
    ('Innovation and adoption', 'What evidence would give an organisation confidence to use a model in a particular service?', 'Decision theory can help translate errors into operational costs and compare a pilot with current practice.'),
    ('Responsible and trustworthy AI', 'How reliably does a system perform when the people, conditions or data it encounters change?', 'Uncertainty quantification, verification and rare-event estimation can help teams test failure claims.'),
    ('Data and infrastructure', 'What data and computing resources make an AI experiment informative and reproducible?', 'Sampling design can identify gaps in a dataset. Numerical linear algebra can make better use of limited memory and compute.'),
]


def link(href, label, css=''):
    return f'<a class="{css}" href="{escape(href, quote=True)}">{escape(label)}</a>'


def page(slug, title, body):
    nav = ''.join(f'<a href="{s}.html" class="{("nav-join" if s=="join" else "")}"' + (' aria-current="page"' if s == slug else '') + f'>{label}</a>' for s,label in LINKS)
    (OUT/(slug+'.html')).write_text(f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)} | KE Hub IS-8 AI Community</title><meta name="description" content="The UK mathematical sciences knowledge exchange community for artificial intelligence. Explore our remit, priorities, planned events and news."><link rel="stylesheet" href="style.css"></head><body><a class="skip" href="#main">Skip to content</a>
<header><div class="wrap top"><a class="brand" aria-label="KE Hub IS-8 AI Community home" href="index.html"><span class="logo" aria-hidden="true"></span>KE Hub <small>IS-8 AI<br>Community</small></a><nav aria-label="Main navigation">{nav}</nav></div></header>
<main id="main">{body}</main><footer><div class="wrap foot"><strong>KE Hub · IS-8 AI Community</strong><div>{link(HUB,"National KE Hub")} {link(MAIL,"Contact the team")} {link(HUB+"privacy-policy/","Hub privacy policy")}</div></div></footer></body></html>''')


def intro(label, title, lead):
    return f'<div class="intro"><div class="wrap"><div class="eyebrow">{label}</div><h1>{title}</h1><p class="lead">{lead}</p></div></div>'


def section(content):
    return f'<section class="wrap section">{content}</section>'


def row(label, heading, body, anchor=''):
    return f'<article class="row" id="{anchor}"><div class="meta">{label}</div><div><h2>{heading}</h2><p>{body}</p></div></article>'


def signpost():
    return '<section class="tint section"><div class="wrap mail"><div><h2>Stay in touch</h2><p>Get news of events, funding opportunities and ways to take part.</p></div>' + link('join.html','Mailing list','btn darkbtn') + '</div></section>'


def read_news():
    items = []
    for path in sorted((ROOT/'news').glob('*.md'), reverse=True):
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}-[a-z0-9-]+', path.stem):
            raise ValueError(f'Use YYYY-MM-DD-short-title.md for {path.name}')
        day = date.fromisoformat(path.stem[:10])
        title, _, body = path.read_text().strip().partition('\n')
        if not title.startswith('# ') or not body.strip():
            raise ValueError(f'Add a # heading and some news in {path.name}')
        paragraphs = [escape(' '.join(p.splitlines())) for p in re.split(r'\n\s*\n',body.strip())]
        items.append((path.stem, day.strftime('%d %B %Y').lstrip('0'),escape(title[2:]),paragraphs))
    return items


def build():
    OUT.mkdir(exist_ok=True)
    shutil.copyfile(ROOT/'public'/'style.css',OUT/'style.css')
    draw_assets(OUT)
    news = read_news()
    cards = ''.join(f'<a class="event" href="events.html#{key}"><img class="tile" src="{key}.svg" alt=""><div class="event-content"><div class="meta">{when}</div><h3>{title}</h3><div class="fine">{status}</div></div></a>' for key,when,title,status,_ in EVENTS)
    hero = '''<section class="hero"><div class="wrap hero-inner"><div class="hero-copy"><div class="eyebrow">IS-8 AI Community</div><h1>Mathematics meets<br><em>artificial intelligence.</em></h1><p>We bring UK mathematical scientists together with businesses, charities and public bodies to identify AI problems they can tackle together and find support for the work.</p><div class="actions"><a class="btn" href="about.html">Explore our remit</a><a href="priorities.html">AI priorities</a></div></div><img class="art" src="knot.svg" alt=""></div></section>'''
    home_events = section('<div class="section-title"><h2>Planned events</h2>'+link('events.html','View programme')+'</div><div class="cards">'+cards+'</div>')
    latest = ''
    if news:
        slug, day, title, paras = news[0]
        latest = section(f'<div class="issue"><div><div class="eyebrow">Community news</div><p class="fine">{day}</p></div><div><h3><a href="news.html#{slug}">{title}</a></h3><p>{paras[0]}</p></div></div>')
    page('index','Home',hero+home_events+latest+signpost())

    about = intro(
        'The community team', 'Our remit',
        'We help UK mathematical scientists and people in business, industry, charities and government '
        'identify AI challenges where mathematics can make a difference. We introduce potential partners and help them '
        'find a way to fund the work.'
    )
    about += section(
        '<div class="copy"><h2>Who we are</h2>'
        '<p>We are the AI community team of the UK Knowledge Exchange Hub for Mathematical Sciences, '
        'hosted by the University of Bristol. The Hub’s community teams bring together volunteers and '
        'share leadership between a mathematical scientist and a co-chair from a partner sector. '
        'A member of the Hub’s management team helps connect this work with the wider network.</p></div>'
    )
    about += section(
        row('Partnerships', 'Find the question and the people to tackle it',
            'A manufacturer might ask whether a fault detector trained on one production line can be trusted on another. '
            'The engineers know which faults matter and what it costs to miss one. A statistician can help design a test '
            'and quantify what the results tell them. We convene community discussions so that people with questions '
            'like this can meet researchers and build on work already under way.', 'partnerships')
        + row('Opportunities', 'Help partners find funding',
              'We share emerging funding calls, flag gaps in support and help people with complementary skills '
              'form teams to bid. Sometimes a KE Hub workshop, working group or short project is a useful first step.', 'opportunities')
        + row('Sandpit', 'Develop ideas for joint projects',
              'Our AI sandpit is a working meeting where partners bring challenges and researchers help shape them '
              'into project ideas. We will draw up a position paper afterwards setting out the questions participants '
              'identify and where there is scope for joint work.', 'sandpit')
        + row('Evidence', 'Show where mathematics makes a difference',
              'We write strategy notes and brief researchers and partner organisations on what we learn. '
              'With the Academy for the Mathematical Sciences, we explain how mathematics can help the UK make '
              'progress on its Industrial Strategy priorities, from improving productivity to making AI systems '
              'more resilient. A public article or podcast is part of our first-year plan.', 'evidence')
        + '<div class="sources">' + link('events.html', 'Planned discussions and sandpit')
        + link(HUB, 'Explore the national KE Hub')
        + '</div>'
    )
    page('about','Our remit',about+signpost())

    team = intro('KE Hub', 'IS-8 AI team', 'The people bringing mathematical research and practical AI challenges together.')
    for group, members in TEAM.items():
        profiles = ''.join(
            f'<article class="story"><h3>{link(url, name)}</h3>'
            f'<p><strong>{escape(affiliation)}</strong><br>{escape(note)}</p></article>'
            for name, affiliation, note, url in members
        )
        team += section(f'<div class="issue"><h2>{escape(group)}</h2><div>{profiles}</div></div>')
    page('team', 'IS-8 AI team', team)

    priorities = intro('Industrial Strategy','AI priorities','AI sits within Digital and Technologies, one of the eight growth sectors in the UK’s Modern Industrial Strategy. Its applications reach across the other seven.')
    priorities += section('<div class="copy"><h2>The eight sectors</h2><p>Advanced manufacturing, clean energy industries, creative industries, defence, digital and technologies, financial services, life sciences, and professional and business services.</p><h2>Where maths can contribute</h2><p>UK Research and Innovation (UKRI) sets out six areas for AI investment. The examples below illustrate questions researchers and partners could explore together.</p></div>')
    priorities += section(''.join(row('UKRI action area',title,question+' '+example,f'area-{i}') for i,(title,question,example) in enumerate(PRIORITIES,1))+'<div class="sources">'+link(UKRI,'UKRI’s AI strategic framework')+link(GOV,'Government sector definitions')+'</div>')
    page('priorities','AI priorities',priorities)

    events = intro('The programme','Planned events','Two gatherings are planned for early 2027. Dates and participation details will appear here as the team confirms them.')
    events += section(''.join(row(when+'<br>'+status,title,body,key) for key,when,title,status,body in EVENTS)+'<div class="copy"><h2>Ideas for the sandpit</h2><p>Candidate themes include assurance and explainability, efficient and sustainable AI, AI for science and engineering, and evaluation of AI agents. Partners can help shape the programme by describing a decision, dataset or constraint that makes one of these questions pressing.</p><div class="actions">'+link(MAIL,'Suggest a challenge','btn darkbtn')+link(HUB+'events-activities/sandpits/','About KE Hub sandpits')+'</div></div>')
    page('events','Planned events',events+signpost())

    articles = ''.join(f'<article class="story" id="{slug}"><div class="meta">{day}</div><h2>{title}</h2>'+''.join(f'<p>{p}</p>' for p in paras)+'</article>' for slug,day,title,paras in news)
    page('news','Community news',intro('Updates','Community news','News from the IS-8 AI Community Team, including work in progress and ways to contribute.')+section('<div class="copy">'+articles+'<div class="sources">'+link(MAIL,'Contact the community team')+'</div></div>')+signpost())
    url = json.loads((ROOT/'settings.json').read_text())['community_list_url']
    community = ''
    if url:
        if urlsplit(url).scheme != 'https' or not urlsplit(url).hostname:
            raise ValueError('The community list needs an HTTPS subscription page.')
        community = '<h2>IS-8 AI announcements</h2><p>Subscribe to announcements from the AI community team about its events, opportunities and publications.</p><div class="actions">'+link(url,'Join the AI announcement list','btn darkbtn')+'</div>'
    mail = intro('Get involved','Mailing list','Choose how you hear about mathematical sciences knowledge exchange across the UK.')
    mail += section('<div class="copy">'+community+'<h2>National KE Hub updates</h2><p>The Hub’s fortnightly newsfeed covers events, funding and opportunities across the mathematical sciences. Its sign-up form also lets you choose whether the Hub may contact you about opportunities relevant to your organisation.</p><div class="actions">'+link(NEWSLETTER,'Join the KE Hub mailing list','btn darkbtn')+'</div><p class="fine" style="margin-top:1rem">The form is hosted by the national KE Hub. You can unsubscribe using the link in its emails.</p><h2>Contact the AI community team</h2><p>To share a challenge, suggest a speaker or ask about the planned events, email the Hub with “IS-8 AI community” in the subject.</p><div class="actions">'+link(MAIL,'kehub@bristol.ac.uk')+'</div></div>')
    page('join','Mailing list',mail)


if __name__ == '__main__':
    build()

