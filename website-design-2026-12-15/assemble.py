import re,json,html
from bs4 import BeautifulSoup
src=open('/tmp/wd/services_seo-for-contractors.html',encoding='utf-8').read()
body=open('/tmp/build/body.html',encoding='utf-8').read()
css=open('/tmp/build/wd.css',encoding='utf-8').read()
a=src.index('<div class="rf">')
b=src.index('<script type="application/ld+json">{"@context": "https://schema.org", "@type": "FAQPage"')
e=src.index('</script>',b)+len('</script>')
s=BeautifulSoup(body,'lxml')
qa=[{"@type":"Question","name":d.summary.get_text(' ',strip=True),"acceptedAnswer":{"@type":"Answer","text":' '.join(d.find('div').get_text(' ',strip=True).split()).replace(' .','.')}} for d in s.select('details')]
ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":qa})+'</script>'
out=src[:a]+body+ld+'<style id="arm-wd-page">'+css+'</style>'+src[e:]
title="Website Design for Contractors → Built to Book Jobs"
out=re.sub(r'<title>[^<]*</title>','<title>'+html.escape(title)+'</title>',out,1)
out=out.replace('<head>','<head><base href="https://andrewryanmarketing.com/">',1)
# drop canonical/og to avoid confusion in mock
out=re.sub(r'<link rel="canonical"[^>]*>','',out)
open('/tmp/build/website-design-mockup.html','w',encoding='utf-8').write(out)
print(len(out), len(qa))
