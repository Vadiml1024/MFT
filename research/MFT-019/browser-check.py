from pathlib import Path
from playwright.sync_api import sync_playwright
import json
path=Path(__file__).with_name('instrument-preview-v2.html').resolve()
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':320,'height':750})
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url))
    page.set_content(path.read_text(encoding='utf-8'))
    assert page.title()=='MFT-019 instrument preview v2'
    left=page.locator('#left').inner_text(); right=page.locator('#right').inner_text()
    page.locator('#swap').click(); assert page.locator('#left').inner_text()==right and page.locator('#right').inner_text()==left
    assert page.locator('#question').evaluate('(e)=>e===document.activeElement')
    page.locator('#swap').click(); assert page.locator('#left').inner_text()==left
    for i,choice in enumerate(['left','right','tie','incomparable','unknown','skip']):
        page.locator('[data-choice='+choice+']').click()
        assert ('Example '+str(i+2) if i<5 else 'Preview ended') in page.locator('#progress').inner_text()
    assert page.locator('[data-choice]:disabled').count()==6 and page.locator('#swap').is_disabled()
    assert page.locator('#restart').evaluate('(e)=>e===document.activeElement')
    page.locator('#restart').click(); assert page.locator('#left').inner_text()==left
    page.locator('#exit').click(); assert 'Preview ended' in page.locator('#progress').inner_text()
    page.locator('#restart').click(); assert page.locator('#progress').inner_text()=='Example 1 of 6'
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert page.evaluate("!document.querySelector('form')")
    assert not errors and not requests
    print(json.dumps({'chromium':browser.version,'viewport':[320,750],'checks':'all assertions passed','requests':len(requests),'external_requests':len(requests),'page_errors':errors,'empirical_observations':0},indent=2))
    browser.close()
