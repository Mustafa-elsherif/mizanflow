"""Run real Chromium, using only the fictional fixture and local HTTP."""
import subprocess, sys, time, tempfile, os
from pathlib import Path
from urllib.request import urlopen
from playwright.sync_api import sync_playwright, expect
root=Path(__file__).resolve().parents[1]
server=subprocess.Popen([sys.executable,'-m','http.server','18765','--bind','127.0.0.1','--directory',str(root/'app')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    url='http://127.0.0.1:18765/'
    for _ in range(50):
        try:
            urlopen(url,timeout=1).close();break
        except OSError:time.sleep(.1)
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None)
        for width,height in [(1440,900),(390,844)]:
            ctx=browser.new_context(viewport={'width':width,'height':height},accept_downloads=True)
            page=ctx.new_page();errors=[];external=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.on('request',lambda r:external.append(r.url) if not r.url.startswith(url) else None)
            page.goto(url)
            expect(page.locator('#productbody tr')).to_have_count(6)
            assert page.locator('#profit').inner_text()!='—'
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+2')
            with tempfile.TemporaryDirectory() as tmp:
                for ident,name in [('ordersTemplate','orders.csv'),('productsTemplate','products.csv')]:
                    with page.expect_download() as d:page.locator('#'+ident).click()
                    d.value.save_as(str(Path(tmp)/name))
                page.locator('#clear').click();expect(page.locator('#productbody tr')).to_have_count(0)
                page.locator('#orders').set_input_files(str(Path(tmp)/'orders.csv'))
                page.locator('#costs').set_input_files(str(Path(tmp)/'products.csv'))
                page.locator('#upload').click();expect(page.locator('#productbody tr')).to_have_count(6)
                expect(page.locator('#source')).to_have_text('ملفاتك المحلية')
                with page.expect_download() as d:page.locator('#report').click()
                assert d.value.suggested_filename=='mizanflow-report.csv'
            old=page.locator('#scprofit').inner_text();page.locator('#discount').fill('50');assert page.locator('#scprofit').inner_text()!=old
            assert not errors,errors;assert not external,external
            ctx.close()
        browser.close()
    print('BROWSER_SMOKE_OK desktop/mobile, CSV import/export, scenario, no external requests')
finally:
    server.terminate();server.wait(timeout=10)
