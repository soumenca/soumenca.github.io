from pathlib import Path
import json,html,re,hashlib
from urllib.parse import urlencode, quote
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'content.json').read_text())
site=data['site']
esc=html.escape
css_version=hashlib.sha256((root/'assets/site.css').read_bytes()).hexdigest()[:12]
js_version=hashlib.sha256((root/'assets/site.js').read_bytes()).hexdigest()[:12]
nav=[('index.html','Home'),('research.html','Research'),('publications.html','Publications'),('teaching.html','Teaching & Supervision'),('consulting.html','Consulting & Training'),('news.html','Talks & News'),('about.html','About')]
profiles={'Google Scholar':'https://scholar.google.co.in/citations?user=yuB4f7IAAAAJ&hl=en','ORCID':'https://orcid.org/0000-0002-8360-5309','LinkedIn':'https://www.linkedin.com/in/soumen-ghosh-aaa58ba4/','GitHub':'https://github.com/soumenca'}
def link(label,url,cls='',new_tab=False):
 extra=' target="_blank" rel="noopener noreferrer" aria-label="'+esc(label+' (opens in a new tab)',quote=True)+'"' if new_tab else ''
 return f'<a class="{cls}" href="{esc(url,quote=True)}"{extra}>{esc(label)}</a>'
def blocks(bs):
 out=''
 for b in bs:
  t=b['text'].replace('Academic engagement in research and teaching.','Appointed September 2026.').replace('AES HDR travel award (2023)','UQ HDR travel support to attend AES (2023)')
  if t.startswith('Google Scholar'):continue
  tag=b['tag']
  if tag=='ul':out+='<ul>'+''.join('<li>'+esc(s)+'</li>' for s in t.splitlines() if s.strip())+'</ul>';continue
  ls=t.splitlines();txt='<br>'.join(('<strong>'+esc(s)+'</strong>') if i==0 and len(ls)>1 else esc(s) for i,s in enumerate(ls))
  txt=txt.replace('soumen.ghosh@uq.edu.au',link('soumen.ghosh@uq.edu.au','mailto:soumen.ghosh@uq.edu.au'))
  if b.get('link_url'):txt+=' '+link(b['link_label'],b['link_url'])
  block_id=' id="'+esc(b['id'],quote=True)+'"' if b.get('id') else ''
  out+=f'<{tag}{block_id}>{txt}</{tag}>\n'
 return out

def page(name,title,desc,body,home=False):
 navigation=''.join(f'<a href="{f}"'+(' aria-current="page"' if f==name else '')+f'>{esc(label)}</a>' for f,label in nav)
 profile=''.join(link(k,v) for k,v in profiles.items())
 body_class=' class="home"' if home else ''
 fulltitle=site['home_title'] if home else title+' | Soumen Ghosh'
 doc=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(fulltitle)}</title><meta name="description" content="{esc(desc,quote=True)}"><meta name="theme-color" content="#123c43"><meta property="og:title" content="{esc(fulltitle,quote=True)}"><meta property="og:description" content="{esc(desc,quote=True)}"><meta property="og:type" content="website"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/site.css?v={css_version}"><script src="assets/site.js?v={js_version}" defer></script></head><body{body_class}><a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="nav-wrap"><a class="wordmark" href="index.html">Soumen Ghosh<span>Researcher · Brisbane</span></a><button class="menu-toggle" aria-expanded="false" aria-controls="navigation">Menu <span aria-hidden="true">☰</span></button><nav id="navigation" aria-label="Main navigation">{navigation}</nav></div></header><main id="main">{body}</main><footer><div class="footer-inner"><div><a class="wordmark" href="index.html">Soumen Ghosh, PhD</a><p>{esc(site["footer_summary"])}</p><a href="about.html#contact">Contact</a></div><div class="footer-links">{profile}</div></div><div class="footer-bottom">Brisbane, Australia<span>Updated December 2026</span></div></footer></body></html>'''
 (root/name).write_text(doc)

def heading(kicker,title,intro=''):
 return f'<div class="page-heading"><p class="eyebrow">{kicker}</p><h1>{title}</h1>'+ (f'<p class="lede">{intro}</p>' if intro else '')+'</div>'
research_cards=[('01','Neuroimaging & neurological disease','Structural and diffusion MRI, epilepsy lesion detection and imaging biomarkers of neurodegeneration.'),('02','Occupational lung disease & thoracic imaging','Quantitative CT and the relationship between lung structure, disease and pulmonary function.'),('03','Cancer imaging','PET–CT tumour segmentation and evaluation across cancer types and patient cohorts.')]
cards=''.join(f'<a class="theme-card" href="research.html#theme-{i}"><span class="number">{n}</span><h3>{esc(t)}</h3><p>{esc(d)}</p><span class="card-link">Explore theme <span aria-hidden="true">↗</span></span></a>' for i,(n,t,d) in enumerate(research_cards,1))
home=f'''<section class="hero"><div class="hero-copy"><p class="eyebrow">Soumen Ghosh, PhD</p><h1>Clinical Data<br><span>&amp; Imaging AI</span></h1><p class="lede">{esc(site["home_intro"])}</p><div class="button-row">{link('Explore my research','research.html','button primary')}</div></div><aside class="profile"><img src="assets/soumen-ghosh.png" width="1280" height="1635" alt="Soumen Ghosh" fetchpriority="high"><p>Brisbane, Australia</p><a href="about.html#contact">Get in touch ↗</a></aside></section><section class="affiliations" aria-label="Current appointments"><div><span>Senior Researcher</span><strong>I-MED Radiology Network</strong></div><div><span>Honorary Fellow</span><strong>The University of Queensland</strong></div><div><span>Adjunct Lecturer</span><strong>Charles Darwin University</strong></div></section><section class="section"><div class="section-top"><div><p class="eyebrow">Research focus</p><h2>Research areas</h2></div>{link("Research design and delivery ↗","research.html#delivery-title","text-link")}</div><div class="theme-grid">{cards}</div></section><section class="section split"><div><p class="eyebrow">Latest updates</p><h2>Research &amp; academic news</h2><a class="text-link" href="news.html">All talks &amp; news ↗</a></div><div class="news-list"><article><time>October 2026</time><h3>MRI benchmarking paper accepted at CVIP 2026</h3><p>Benchmarking MRI representations for deep learning-based focal cortical dysplasia segmentation.</p><a href="publications.html#mri-benchmarking-cvip-2026">View paper details ↗</a></article><article><time>September 2026</time><h3>CRIL-U-Net accepted at MICAD 2026</h3><p>Compact ratio-interaction learning for focal cortical dysplasia segmentation from T1w and FLAIR MRI.</p><a href="publications.html">View publication details ↗</a></article></div></section><section class="collaboration"><p class="eyebrow">Work with me</p><h2>Consulting &amp; Training</h2><p>{esc(data["consulting"]["home_summary"])}</p><div class="button-row">{link('Explore consulting & training','consulting.html','button primary')}{link('Teaching & supervision','teaching.html','button secondary')}</div></section>'''
page('index.html','Home','Soumen Ghosh: clinical data, medical imaging and AI research, consulting and training. Based in Brisbane, Australia.',home,True)
rs=data['research'];intro=rs[0]['text'];content='';idx=0
for b in rs[1:]:
 if b['tag']=='h2':
  if idx:content+='</section>'
  idx+=1;content+=f'<section class="research-area" aria-labelledby="theme-{idx}"><h3 id="theme-{idx}">{esc(b["text"])}</h3>'
 elif b['tag']=='project':
  outputs='<ul class="project-outputs" aria-label="Related research outputs">'+''.join('<li>'+link(o['label']+' ↗',o['url'])+'</li>' for o in b['outputs'])+'</ul>' if b['outputs'] else ''
  content+=f'<article class="research-project"><h4>{esc(b["title"])}</h4><div><p class="project-question">{esc(b["question"])}</p><p class="project-contribution">{esc(b["contribution"])}</p>{outputs}</div></article>'
if idx:content+='</section>'
delivery=data['research_delivery']
capabilities=''.join(f'<article class="research-capability"><span class="capability-number" aria-hidden="true">{i:02d}</span><h3>{esc(item["title"])}</h3><p>{esc(item["text"])}</p></article>' for i,item in enumerate(delivery['capabilities'],1))
delivery_section=f'<section class="research-delivery" aria-labelledby="delivery-title"><div class="delivery-heading"><h2 id="delivery-title">{esc(delivery["title"])}</h2><p class="delivery-intro">{esc(delivery["intro"])}</p></div><div class="research-capabilities">{capabilities}</div></section>'
projects='<section class="research-projects" aria-labelledby="projects-title"><h2 id="projects-title">Research Areas and Selected Projects</h2><div class="research-area-links" aria-label="Research areas">'+''.join(f'<a href="#theme-{i}">{esc(t)}</a>' for i,t in enumerate((b['text'] for b in rs if b['tag']=='h2'),1))+'</div>'+content+'</section>'
page('research.html','Research','Clinical data, medical imaging and AI research: study design, data collection, method development, validation and publication.', '<div class="research-page">'+heading('Clinical data · Imaging · AI','Research',esc(intro))+delivery_section+projects+'</div>')
# Bibliographic links remain attached to the corresponding paper, including repeated labels.
refs={2:('Preprint','https://arxiv.org/abs/2608.03185'),3:('Read on arXiv','https://arxiv.org/abs/2607.15605'),4:('Read on arXiv','https://arxiv.org/abs/2404.10290'),6:('Read article','https://doi.org/10.3389/fneur.2024.1383773'),7:('Read article','https://doi.org/10.1186/s13550-024-01100-x'),10:('Publisher','https://doi.org/10.1109/ICARCV.2018.8581147'),11:('Publisher','https://doi.org/10.1007/978-3-319-69900-4_32'),12:('Publisher','https://doi.org/10.1007/978-3-319-49397-8_4')}
category='';pubs='';count=0
for i,b in enumerate(data['publications']):
 if b['tag']=='h2':category=b['text'];continue
 if i==0:continue
 ls=b['text'].splitlines();title=ls[0];details=ls[1:]
 if i in refs:
  label,url=refs[i];details=[s.replace(label+'.','').strip() for s in details];source=link(label+' ↗',url,'text-link')
 else:source=''
 if b.get('source_url'):source=link(b.get('source_label','Source')+' ↗',b['source_url'],'text-link',new_tab=True)
 if b.get('id')=='pet-ct-cvip-2025':source+=' · '+link('Open preprint ↗','https://arxiv.org/abs/2508.18612','text-link',new_tab=True)
 pub_id=' id="'+esc(b['id'],quote=True)+'"' if b.get('id') else ''
 pubs+=f'<article class="publication"{pub_id} data-category="{esc(category,quote=True)}"><p class="pub-type">{esc(category)}</p><h2>{esc(title)}</h2>'+''.join('<p>'+esc(s)+'</p>' for s in details if s)+source+'</article>';count+=1
cats=['Recent papers & preprints','Journal articles','Published conference papers','Conference Abstracts']
filters='<div class="filters"><label>Search publications<input id="publication-search" type="search" placeholder="Title, author or year…"></label><label>Publication type<select id="publication-type"><option value="">All outputs</option>'+''.join(f'<option>{esc(c)}</option>' for c in cats)+'</select></label></div>'
page('publications.html','Publications','Selected papers, preprints and conference abstracts, with authors and source links.',heading('Publications','Research outputs','Selected publications in medical imaging and machine learning. Browse the broader record on '+link('Google Scholar',profiles['Google Scholar'])+'.')+filters+f'<p id="result-count" role="status">{count} selected outputs</p><div class="publications">'+pubs+'</div><p id="no-results" hidden>No matching publications. Try another title, author or year.</p>')
# Keep related teaching content together instead of rendering every heading as a peer.
teaching_sections={}
for b in data['teaching'][1:]:
 if b['tag']=='h2':
  teaching_section=b['text'];teaching_sections[teaching_section]=[]
 else:teaching_sections[teaching_section].append(b)
appointments=''
for b in teaching_sections['Academic teaching']:
 institution,description=b['text'].split('\n',1)
 institution,separator,status=institution.partition(' — ')
 status_html=f'<p class="teaching-appointment-note">{esc(status.capitalize())}</p>' if separator else ''
 appointments+=f'<article class="teaching-appointment"><div><h3>{esc(institution)}</h3>{status_html}</div><p>{esc(description)}</p></article>'
student_enquiry=teaching_sections['Student enquiries'][0]
training=teaching_sections['Professional training'][0]
teaching=f'''<div class="teaching-page">
{heading('Teaching · Supervision · Training','Teaching &amp; Supervision',esc(data['teaching'][0]['text']))}
<section class="academic-teaching" aria-labelledby="academic-teaching-title"><h2 id="academic-teaching-title">Academic teaching</h2><div class="teaching-appointments">{appointments}</div></section>
<section class="supervision-panel" aria-labelledby="supervision-title"><h2 id="supervision-title">Research supervision</h2><div class="supervision-grid"><div class="supervision-description">{blocks(teaching_sections['Research supervision'])}</div><div class="supervision-projects"><h3>Potential project areas</h3>{blocks(teaching_sections['Potential project areas'])}</div></div><div class="student-enquiry"><div><h3>Student enquiries</h3><p>{esc(student_enquiry['text'])}</p></div>{link('Discuss a student project ↗',student_enquiry['link_url'],'text-link')}</div></section>
<section class="teaching-training" aria-labelledby="training-title"><div><h2 id="training-title">Professional training</h2><p>{esc(training['text'])}</p></div>{link('Explore Clinical AI training ↗',training['link_url'],'text-link')}</section>
</div>'''
page('teaching.html','Teaching & Supervision','Teaching experience, undergraduate and postgraduate research supervision, and professional Clinical AI training.',teaching)
page('news.html','Talks & News','Academic appointments, research updates, invited talks and conference contributions.',heading('Talks &amp; News','Talks &amp; News','Research updates, conference contributions and invited talks.')+'<div class="prose standalone news-prose">'+blocks(data['talks'])+'</div>')
page('about.html','About','Biography, academic appointments, education and downloadable CV for Soumen Ghosh.',heading('About','Soumen Ghosh, PhD',esc(site['role'])+' based in Brisbane, Australia.')+'<div class="prose standalone">'+blocks(data['about'])+'</div>')

c=data['consulting']
def enquiry(subject,body=None):
 params={'subject':subject}
 if body:params['body']=body
 return 'mailto:soumen.ghosh@uq.edu.au?'+urlencode(params,quote_via=quote)
brief='Hello Soumen,\n\nI would like to discuss a project or training need.\n\nMy goal:\nSupport needed:\nPreferred timeframe:\nOrganisation or team (optional):\n\nBest wishes,\n'
offers=''.join('<article class="service-card"><p class="service-audience">'+esc(o['audience'])+'</p><h3>'+esc(o['title'])+'</h3><p>'+esc(o['description'])+'</p><ul>'+''.join('<li>'+esc(t)+'</li>' for t in o['topics'])+'</ul><div class="service-deliverable"><h4>Possible deliverables</h4><p>'+esc(o['deliverable'])+'</p></div>'+link(o['cta']+' ↗',enquiry(o['subject'],brief),'text-link service-cta')+'</article>' for o in c['offers'])
steps=''.join('<li><span class="step-number" aria-hidden="true">0'+str(i)+'</span><div><h3>'+esc(step['title'])+'</h3><p>'+esc(step['text'])+'</p></div></li>' for i,step in enumerate(c['process'],1))
course=c['course']
consulting=f'''<div class="consulting-page">
<section class="consulting-hero" aria-labelledby="consulting-title"><div><p class="eyebrow">Consulting &amp; Training</p><h1 id="consulting-title">{esc(c['headline'])}</h1><p class="lede">{esc(c['intro'])}</p><div class="button-row">{link('Discuss your project',enquiry('Consulting or training enquiry',brief),'button primary')}{link('Explore services','#services','text-link')}</div><p class="hero-note">Research consulting · AI evaluation · Team training</p></div><aside class="consultant-profile"><img src="assets/soumen-ghosh.png" width="1280" height="1635" alt="Soumen Ghosh" fetchpriority="high"><div><strong>Soumen Ghosh, PhD</strong><p>{esc(site["role"])}<br>Brisbane, Australia</p>{link('Experience & background ↗','about.html','text-link')}</div></aside></section>
<section id="services" class="consulting-services" aria-labelledby="services-title"><div class="consulting-section-heading"><p class="eyebrow">How I can help</p><h2 id="services-title">Specialist support, scoped to your needs.</h2><p>Choose the support that fits your next step. Each engagement starts with an agreed scope and deliverables.</p></div><div class="service-grid">{offers}</div></section>
<section class="engagement-process" aria-labelledby="process-title"><h2 id="process-title">How we work together</h2><ol>{steps}</ol></section>
<section class="course-panel" aria-labelledby="course-title"><div><p class="status-label">{esc(course['status'])}</p><h2 id="course-title">{esc(course['title'])}</h2><p>{esc(course['description'])}</p><p>{esc(course['detail'])}</p></div><div class="course-action">{link('Discuss course delivery',enquiry('Clinical AI course — delivery enquiry','Hello Soumen,\n\nI would like to discuss delivery of your Clinical AI course.\n\nMy team or organisation:\nAudience and learning priorities:\nPreferred format:\nPreferred dates:\n\nBest wishes,\n'),'button secondary')}</div></section>
<section class="consulting-contact" aria-labelledby="enquiry-title"><div><p class="eyebrow">Let’s talk</p><h2 id="enquiry-title">What are you working on?</h2><p>{esc(c['contact_intro'])}</p></div><div class="contact-action">{link('Send a project enquiry',enquiry('Consulting or training enquiry',brief),'button primary')}<p class="email-note">Opens an email with a short project outline.</p></div></section>
</div>'''
page('consulting.html','Consulting & Training','Research design and delivery, clinical and imaging AI evaluation, and tailored training with Soumen Ghosh. Discuss your project or arrange delivery of the Clinical AI course.',consulting)

print('Built seven static pages')
