from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];catalog=json.loads((root/'catalog.json').read_text())
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(root),**kwargs)
    def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=server.serve_forever,daemon=True).start()
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        for w in (930,390,320):
            for motion in ('no-preference','reduce'):
                ctx=browser.new_context(viewport={'width':w,'height':900},reduced_motion=motion)
                page=ctx.new_page();page.goto(f'http://127.0.0.1:{server.server_port}/')
                page.wait_for_function('(n)=>document.querySelectorAll(".control-card").length===n',arg=len(catalog))
                for c in catalog:
                    h=page.locator(c['tag']);h.scroll_into_view_if_needed();assert h.evaluate('(e)=>!!e.shadowRoot'), f'Custom element failed to construct: {c["tag"]}'
                    page.wait_for_function('(tag)=>[...document.querySelector(tag).shadowRoot.querySelectorAll("img:not([hidden])")].every(i=>i.complete&&i.naturalWidth>0)',arg=c['tag'])
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                sw=page.locator('tessera-mosaic-switch')
                sw.get_by_role('switch').click();assert sw.get_by_role('status').inner_text()=='ON'
                sw.get_by_role('switch').press('Space');assert sw.get_by_role('status').inner_text()=='OFF'
                rail=page.locator('tessera-glaze-stepper')
                rail.get_by_role('slider').press('End');assert rail.get_by_role('status').inner_text()=='5 / 5'
                rail.get_by_role('slider').press('Home');assert rail.get_by_role('status').inner_text()=='0 / 5'
                choice=page.locator('tessera-tile-choice')
                choice.get_by_role('radio',name='Emerald').click();assert choice.get_by_role('status').inner_text()=='Emerald selected'
                choice.get_by_role('radio',name='Cobalt').press('Space');assert choice.get_by_role('status').inner_text()=='Cobalt selected'
                if len(catalog)>=6:
                    trio=page.locator('tessera-tile-toggle-trio')
                    trio.get_by_role('checkbox',name='Polish').check();assert trio.get_by_role('status').inner_text()=='2 of 3 enabled'
                    trio.get_by_role('button',name='All').click();assert trio.get_by_role('status').inner_text()=='3 of 3 enabled'
                    trio.get_by_role('button',name='None').click();assert trio.get_by_role('status').inner_text()=='0 of 3 enabled'
                    stack=page.locator('tessera-count-stack')
                    for _ in range(3):stack.get_by_role('button',name='Add slab').click()
                    assert stack.get_by_role('status').inner_text()=='5 / 5 slabs'
                    assert stack.get_by_role('button',name='Add slab').is_disabled()
                    for _ in range(5):stack.get_by_role('button',name='Remove slab').click()
                    assert stack.get_by_role('status').inner_text()=='0 / 5 slabs'
                    disclosure=page.locator('tessera-hinged-disclosure')
                    disclosure.get_by_role('button',name='Open detail').click()
                    assert disclosure.get_by_text('Hand glazed').is_visible()
                    assert disclosure.get_by_role('status').inner_text()=='OPEN'
                    disclosure.get_by_role('button',name='Close detail').click()
                    assert not disclosure.get_by_text('Hand glazed').is_visible()
                if len(catalog)>=9:
                    tabs=page.locator('tessera-ceramic-tabs')
                    tabs.get_by_role('tab',name='Shape').press('ArrowRight')
                    assert tabs.get_by_role('status').inner_text()=='Glaze selected'
                    assert tabs.get_by_role('tabpanel',name='Glaze').is_visible()
                    tabs.get_by_role('tab',name='Glaze').press('End')
                    assert tabs.get_by_role('status').inner_text()=='Finish selected'
                    tabs.get_by_role('tab',name='Finish').press('Home')
                    assert tabs.get_by_role('status').inner_text()=='Shape selected'
                    date=page.locator('tessera-calendar-tile')
                    date.get_by_role('button',name='Next day').click();assert date.get_by_role('status').inner_text()=='2028-02-29'
                    date.get_by_role('button',name='Next day').click();assert date.get_by_role('status').inner_text()=='2028-03-01'
                    date.get_by_role('button',name='Previous day').click();assert date.get_by_role('status').inner_text()=='2028-02-29'
                    cap=page.locator('tessera-sliding-cap')
                    cap.get_by_role('button',name='Reveal sample').click();assert cap.get_by_role('status').inner_text()=='MOSA-31'
                    cap.get_by_role('button',name='Hide sample').click();assert cap.get_by_role('status').inner_text()=='••••-••'
                if len(catalog)>=12:
                    search=page.locator('tessera-mosaic-search')
                    search.get_by_role('searchbox').fill('cobalt')
                    assert search.get_by_role('status').inner_text()=='1 match'
                    search.get_by_role('searchbox').fill('unknown')
                    assert search.get_by_role('status').inner_text()=='0 matches'
                    search.get_by_role('button',name='Clear').click()
                    assert search.get_by_role('status').inner_text()=='4 matches'
                    prog=page.locator('tessera-tile-progress')
                    for _ in range(6):prog.get_by_role('button',name='Increase progress').click()
                    assert prog.get_by_role('status').inner_text()=='100%'
                    assert prog.get_by_role('button',name='Increase progress').is_disabled()
                    for _ in range(10):prog.get_by_role('button',name='Decrease progress').click()
                    assert prog.get_by_role('status').inner_text()=='0%'
                    photo=page.locator('tessera-photo-intake')
                    photo.locator('input[type=file]').set_input_files(str(root/'assets'/'switch-tile.webp'))
                    page.wait_for_function("document.querySelector('tessera-photo-intake').shadowRoot.querySelector('.preview').naturalWidth>0")
                    assert 'switch-tile.webp' in photo.get_by_role('status').inner_text()
                    photo.locator('input[type=file]').set_input_files({'name':'bad.txt','mimeType':'text/plain','buffer':b'not an image'})
                    assert 'previous selection preserved' in photo.get_by_role('status').inner_text()
                    assert photo.locator('.preview').is_visible()
                    photo.get_by_role('button',name='Remove').click();assert photo.get_by_role('status').inner_text()=='No image selected'
                if len(catalog)>=15:
                    sorter=page.locator('tessera-ceramic-sorter')
                    sorter.get_by_role('button',name='Weight').click()
                    assert sorter.get_by_role('status').inner_text()=='Coral → Emerald → Cobalt'
                    sorter.get_by_role('button',name='Reverse').click()
                    assert sorter.get_by_role('status').inner_text()=='Cobalt → Emerald → Coral'
                    sorter.get_by_role('button',name='Name').click()
                    assert sorter.get_by_role('status').inner_text()=='Cobalt → Coral → Emerald'
                    dual=page.locator('tessera-dual-stops')
                    dual.get_by_label('Minimum').press('End')
                    assert dual.get_by_role('status').inner_text()=='80–80 · span 0'
                    dual.get_by_label('Maximum').press('End')
                    assert dual.get_by_role('status').inner_text()=='80–100 · span 20'
                    dual.get_by_label('Minimum').press('Home')
                    assert dual.get_by_role('status').inner_text()=='0–100 · span 100'
                    note=page.locator('tessera-tile-note')
                    note.get_by_role('textbox').fill('Glaze dry')
                    note.get_by_role('button',name='Save').click()
                    assert note.get_by_role('status').inner_text()=='Saved · 9 characters'
                    note.get_by_role('button',name='Clear').click()
                    assert note.get_by_role('status').inner_text()=='No saved note'
                    note.get_by_role('button',name='Undo').click()
                    assert note.get_by_role('status').inner_text()=='Saved · 9 characters'
                if len(catalog)>=18:
                    time=page.locator('tessera-tile-time-dial')
                    time.get_by_label('Sample time').fill('03:30')
                    assert time.get_by_role('status').inner_text()=='03:30'
                    assert time.locator('.hour').evaluate("(e)=>e.style.getPropertyValue('--angle')")=='15deg'
                    assert time.locator('.minute').evaluate("(e)=>e.style.getPropertyValue('--angle')")=='90deg'
                    blend=page.locator('tessera-ceramic-color-blend')
                    for channel in ('Red','Green','Blue'):blend.get_by_label(channel).press('Home')
                    assert blend.get_by_role('status').inner_text()=='#000000'
                    for channel in ('Red','Green','Blue'):blend.get_by_label(channel).press('End')
                    assert blend.get_by_role('status').inner_text()=='#FFFFFF'
                    copy=page.locator('tessera-tile-copy')
                    ctx.grant_permissions(['clipboard-read','clipboard-write'])
                    copy.get_by_label('Text to copy').fill('MOSAIC 31')
                    copy.get_by_role('button',name='Copy').click()
                    page.wait_for_function("document.querySelector('tessera-tile-copy').shadowRoot.querySelector('output').textContent==='Copied · 9 characters'")
                    assert page.evaluate("navigator.clipboard.readText()")=='MOSAIC 31'
                if len(catalog)>=21:
                    comp=page.locator('tessera-tile-comparison')
                    comp.get_by_role('slider').press('End');assert comp.get_by_role('status').inner_text()=='100% floral'
                    comp.get_by_role('slider').press('Home');assert comp.get_by_role('status').inner_text()=='0% floral'
                    contrast=page.locator('tessera-contrast-preview')
                    assert contrast.get_by_role('status').inner_text()=='21.00:1'
                    contrast.get_by_label('Background').fill('#000000')
                    assert contrast.get_by_role('status').inner_text()=='1.00:1'
                    contrast.get_by_label('Background').fill('#ffffff')
                    assert contrast.get_by_role('status').inner_text()=='21.00:1'
                    queue=page.locator('tessera-tile-file-queue')
                    queue.locator('input[type=file]').set_input_files([str(root/'assets'/'switch-tile.webp'),str(root/'assets'/'choice-tile.webp')])
                    assert queue.get_by_role('status').inner_text()=='2 / 3 queued'
                    queue.locator('input[type=file]').set_input_files([str(root/'assets'/'switch-tile.webp'),str(root/'assets'/'step-carriage.webp')])
                    assert queue.get_by_role('status').inner_text()=='3 / 3 queued · 1 skipped'
                    queue.get_by_role('button',name='Remove switch-tile.webp').click()
                    assert queue.get_by_role('status').inner_text()=='2 / 3 queued'
                    queue.get_by_role('button',name='Clear queue').click()
                    assert queue.get_by_role('status').inner_text()=='0 / 3 queued'
                if len(catalog)>=24:
                    pages=page.locator('tessera-ceramic-pagination')
                    assert pages.get_by_role('button',name='Previous page').is_disabled()
                    pages.get_by_role('button',name='Next page').click();assert pages.get_by_role('status').inner_text()=='Page 2 of 3'
                    pages.get_by_role('button',name='Next page').click();assert pages.get_by_role('status').inner_text()=='Page 3 of 3'
                    assert pages.get_by_role('button',name='Next page').is_disabled()
                    pages.get_by_role('button',name='Previous page').click();assert pages.get_by_role('status').inner_text()=='Page 2 of 3'
                    edit=page.locator('tessera-inline-tile-label')
                    edit.get_by_role('button',name='Edit label').click()
                    edit.get_by_role('textbox').fill('Coral tile')
                    edit.get_by_role('textbox').press('Enter')
                    assert edit.get_by_role('status').inner_text()=='Saved: Coral tile'
                    edit.get_by_role('button',name='Edit label').click()
                    edit.get_by_role('textbox').fill('Discard')
                    edit.get_by_role('textbox').press('Escape')
                    assert edit.get_by_role('status').inner_text()=='Coral tile'
                    tags=page.locator('tessera-mosaic-tag-editor')
                    tags.get_by_role('textbox').fill('Coral')
                    tags.get_by_role('button',name='Add').click()
                    assert tags.get_by_role('status').inner_text()=='3 / 4 tags'
                    tags.get_by_role('textbox').fill('coral')
                    tags.get_by_role('button',name='Add').click()
                    assert tags.get_by_role('status').inner_text()=='3 / 4 tags · Duplicate ignored'
                    tags.get_by_role('button',name='Remove Coral').click()
                    assert tags.get_by_role('status').inner_text()=='2 / 4 tags'
                if len(catalog)>=27:
                    tally=page.locator('tessera-letter-tally')
                    tally.get_by_role('textbox').fill('A 🌙')
                    assert tally.get_by_role('status').inner_text()=='3 characters · 2 words'
                    tally.get_by_role('textbox').fill('')
                    assert tally.get_by_role('status').inner_text()=='0 characters · 0 words'
                    fmt=page.locator('tessera-number-format-tile')
                    assert fmt.get_by_role('status').inner_text()=='123,456.78'
                    fmt.get_by_label('Number locale').select_option('en-IN')
                    assert fmt.get_by_role('status').inner_text()=='1,23,456.78'
                    fmt.get_by_label('Number locale').select_option('de-DE')
                    assert fmt.get_by_role('status').inner_text()=='123.456,78'
                    history=page.locator('tessera-tile-history')
                    history.get_by_role('button',name='+5',exact=True).click()
                    assert history.get_by_role('status').inner_text()=='55 · revision 2/2'
                    history.get_by_role('button',name='Undo').click()
                    assert history.get_by_role('status').inner_text()=='50 · revision 1/2'
                    history.get_by_role('button',name='Redo').click()
                    assert history.get_by_role('status').inner_text()=='55 · revision 2/2'
                    history.get_by_role('button',name='Undo').click()
                    history.get_by_role('button',name='−5',exact=True).click()
                    assert history.get_by_role('status').inner_text()=='45 · revision 2/2'
                    assert history.get_by_role('button',name='Redo').is_disabled()
                if len(catalog)>=30:
                    split=page.locator('tessera-split-action')
                    split.get_by_label('Choose action').select_option('Polish')
                    assert split.get_by_role('status').inner_text()=='Selected Polish · not applied'
                    split.get_by_role('button',name='Apply option').click()
                    assert split.get_by_role('status').inner_text()=='Selected Polish · applied'
                    split.get_by_label('Choose action').select_option('Seal')
                    assert split.get_by_role('status').inner_text()=='Selected Seal · not applied'
                    assert split.locator('.selected').inner_text()=='Applied: Polish'
                    add=page.locator('tessera-address-validation')
                    add.get_by_role('textbox').fill('wrong')
                    assert add.get_by_role('status').inner_text()=='Invalid email syntax'
                    add.get_by_role('textbox').fill('name@example.com')
                    assert add.get_by_role('status').inner_text()=='Syntax valid'
                    zoom=page.locator('tessera-reading-zoom')
                    zoom.get_by_role('slider').press('End')
                    assert zoom.get_by_role('status').inner_text()=='28 px'
                    assert zoom.locator('.sample').evaluate("(e)=>e.style.getPropertyValue('--font')")=='28px'
                    zoom.get_by_role('slider').press('Home')
                    assert zoom.get_by_role('status').inner_text()=='12 px'
                if len(catalog)>=33:
                    transfer=page.locator('tessera-pair-transfer')
                    assert transfer.get_by_role('status').inner_text()=='3 available · 0 selected'
                    transfer.get_by_role('button',name='Move right').click()
                    assert transfer.get_by_role('status').inner_text()=='2 available · 1 selected'
                    assert transfer.get_by_role('button',name='Move right').is_disabled()
                    transfer.get_by_role('combobox').select_option('B')
                    transfer.get_by_role('button',name='Move right').click()
                    assert transfer.get_by_role('status').inner_text()=='1 available · 2 selected'
                    transfer.get_by_role('button',name='Move left').click()
                    assert transfer.get_by_role('status').inner_text()=='2 available · 1 selected'
                    transfer.get_by_role('combobox').select_option('A')
                    transfer.get_by_role('button',name='Move left').click()
                    assert transfer.get_by_role('status').inner_text()=='3 available · 0 selected'
                    ratio=page.locator('tessera-aspect-ratio-tile')
                    ratio.get_by_role('combobox').select_option('16:9')
                    assert ratio.get_by_role('status').inner_text()=='16:9'
                    assert ratio.locator('.proof').evaluate("(el)=>el.style.getPropertyValue('--h')")=='37.125%'
                    ratio.get_by_role('combobox').select_option('3:4')
                    assert ratio.locator('.proof').evaluate("(el)=>el.style.getPropertyValue('--w')")=='49.5%'
                    ratio.get_by_role('combobox').select_option('1:1')
                    assert ratio.get_by_role('status').inner_text()=='1:1'
                    dial=page.locator('tessera-threshold-dial')
                    v=dial.get_by_role('slider',name='Value',exact=True)
                    t=dial.get_by_role('slider',name='Threshold',exact=True)
                    v.press('End')
                    assert dial.get_by_role('status').inner_text()=='100 / 60 · Threshold reached'
                    v.press('Home')
                    assert dial.get_by_role('status').inner_text()=='0 / 60 · Below threshold'
                    t.press('Home')
                    assert dial.get_by_role('status').inner_text()=='0 / 0 · Threshold reached'
                    t.press('End')
                    assert dial.get_by_role('status').inner_text()=='0 / 100 · Below threshold'
                if len(catalog)>=36:
                    span=page.locator('tessera-date-span')
                    assert span.get_by_role('status').inner_text()=='2 elapsed days'
                    span.get_by_label('End date').fill('2024-02-29')
                    assert span.get_by_role('status').inner_text()=='1 elapsed day'
                    span.get_by_label('End date').fill('2024-02-27')
                    assert span.get_by_role('status').inner_text()=='End precedes start'
                    span.get_by_label('End date').fill('')
                    assert span.get_by_role('status').inner_text()=='Choose both dates'
                    money=page.locator('tessera-currency-label')
                    assert money.get_by_role('status').inner_text()=='$1,234.50'
                    money.get_by_role('combobox').select_option('INR')
                    assert money.get_by_role('status').inner_text()=='₹1,234.50'
                    money.get_by_role('combobox').select_option('EUR')
                    assert money.get_by_role('status').inner_text().replace('\u00a0',' ')=='1.234,50 €'
                    money.get_by_role('combobox').select_option('JPY')
                    assert money.get_by_role('status').inner_text()=='￥1,235'
                    wizard=page.locator('tessera-setup-path')
                    assert wizard.get_by_role('button',name='Next step').is_disabled()
                    wizard.get_by_role('textbox').fill('Glaze sample')
                    wizard.get_by_role('button',name='Next step').click()
                    assert wizard.get_by_role('status').inner_text()=='Step 2 of 3 · Finish'
                    assert wizard.get_by_role('button',name='Next step').is_disabled()
                    wizard.get_by_label('Finish choice').select_option('Gloss')
                    wizard.get_by_role('button',name='Next step').click()
                    assert wizard.get_by_role('status').inner_text()=='Step 3 of 3 · Review'
                    wizard.get_by_role('button',name='Confirm setup').click()
                    assert wizard.get_by_role('status').inner_text()=='Confirmed: Glaze sample · Gloss'
                    wizard.get_by_role('button',name='Previous step').click()
                    assert wizard.get_by_role('status').inner_text()=='Step 2 of 3 · Finish'
                    wizard.get_by_label('Finish choice').select_option('Matte')
                    wizard.get_by_role('button',name='Next step').click()
                    wizard.get_by_role('button',name='Confirm setup').click()
                    assert wizard.get_by_role('status').inner_text()=='Confirmed: Glaze sample · Matte'
                if len(catalog)>=39:
                    export=page.locator('tessera-tile-export')
                    assert export.get_by_role('status').inner_text()=='6 tiles · ready'
                    export.get_by_label('Cobalt quantity').fill('5')
                    assert export.get_by_role('status').inner_text()=='9 tiles · ready'
                    with page.expect_download() as dl:
                        export.get_by_role('button',name='Download JSON').click()
                    assert json.loads(Path(dl.value.path()).read_text())==[{'name':'Cobalt','count':5},{'name':'Coral','count':1},{'name':'Emerald','count':3}]
                    with page.expect_download() as dl:
                        export.get_by_role('button',name='Download CSV').click()
                    assert Path(dl.value.path()).read_bytes()==b'name,count\nCobalt,5\nCoral,1\nEmerald,3\n'
                    export.get_by_label('Coral quantity').fill('-1')
                    assert export.get_by_role('button',name='Download JSON').is_disabled()
                    intake=page.locator('tessera-csv-intake')
                    intake.locator('input').set_input_files({'name':'tiles.csv','mimeType':'text/csv','buffer':b'name,count\nCobalt,5\nCoral,1\n'})
                    page.wait_for_function("()=>document.querySelector('tessera-csv-intake').shadowRoot.querySelector('output').textContent==='2 valid records imported'")
                    assert intake.locator('.summary').inner_text()=='2 records · 6 tiles'
                    intake.locator('input').set_input_files({'name':'bad.csv','mimeType':'text/csv','buffer':b'name,count\nCoral,4\nCoral,9\n'})
                    page.wait_for_function("()=>document.querySelector('tessera-csv-intake').shadowRoot.querySelector('output').textContent==='Invalid CSV data · previous records kept'")
                    assert intake.locator('.summary').inner_text()=='2 records · 6 tiles'
                    intake.get_by_role('button',name='Clear imported records').click()
                    assert intake.get_by_role('status').inner_text()=='No imported records'
                    cmd=page.locator('tessera-command-palette')
                    box=cmd.get_by_role('combobox',name='Search local commands')
                    box.fill('case')
                    assert cmd.get_by_role('status').inner_text()=='2 matching commands'
                    box.press('Enter')
                    assert cmd.locator('.sample').inner_text()=='MOSAIC TILE'
                    box.press('ArrowDown')
                    box.press('Enter')
                    assert cmd.locator('.sample').inner_text()=='mosaic tile'
                    box.fill('reverse')
                    box.press('Enter')
                    assert cmd.locator('.sample').inner_text()=='elit ciasom'
                    box.fill('restore')
                    box.press('Enter')
                    assert cmd.locator('.sample').inner_text()=='Mosaic tile'
                    box.press('Escape')
                    assert cmd.get_by_role('status').inner_text()=='4 matching commands'
                if len(catalog)>=42:
                    short=page.locator('tessera-shortcut-recorder')
                    recorder=short.get_by_role('button',name='Record shortcut')
                    recorder.click()
                    assert short.get_by_role('status').inner_text()=='Press a modifier + key'
                    recorder.press('Shift+ArrowUp')
                    assert short.get_by_role('status').inner_text()=='Saved: Shift+Up'
                    recorder.click()
                    recorder.press('Escape')
                    assert short.get_by_role('status').inner_text()=='Recording cancelled'
                    assert short.locator('.mod').inner_text()=='Shift'
                    short.get_by_role('button',name='Clear').click()
                    assert short.get_by_role('status').inner_text()=='No shortcut saved'
                    spac=page.locator('tessera-split-workspace')
                    spac.get_by_role('button',name='25:75').click()
                    assert spac.get_by_role('status').inner_text()=='25% / 75%'
                    assert spac.locator('.panes').evaluate("(el)=>el.style.getPropertyValue('--split')")=='25%'
                    spac.get_by_role('slider').press('End')
                    assert spac.get_by_role('status').inner_text()=='80% / 20%'
                    spac.get_by_role('slider').press('Home')
                    assert spac.get_by_role('status').inner_text()=='20% / 80%'
                    tip=page.locator('tessera-ceramic-tooltip')
                    trigger=tip.get_by_role('button',name='Tile care information')
                    trigger.focus()
                    assert tip.get_by_role('status').inner_text()=='Hint visible'
                    assert tip.get_by_role('tooltip').inner_text()=='Hand-glazed tiles: wipe with a soft cloth.'
                    trigger.press('Escape')
                    assert tip.get_by_role('status').inner_text()=='Hint hidden'
                    trigger.click()
                    assert tip.get_by_role('status').inner_text()=='Hint visible'
                    trigger.click()
                    assert tip.get_by_role('status').inner_text()=='Hint hidden'
                if len(catalog)>=45:
                    joy=page.locator('tessera-directional-joystick')
                    pad=joy.get_by_role('button',name='Position joystick with pointer or arrow keys')
                    pad.press('ArrowRight')
                    pad.press('ArrowUp')
                    assert joy.get_by_role('status').inner_text()=='X 10 · Y 10'
                    joy.get_by_label('Horizontal position').press('End')
                    joy.get_by_label('Vertical position').press('Home')
                    assert joy.get_by_role('status').inner_text()=='X 100 · Y -100'
                    joy.get_by_role('button',name='Center').click()
                    assert joy.get_by_role('status').inner_text()=='X 0 · Y 0'
                    pad.scroll_into_view_if_needed()
                    rect=pad.bounding_box()
                    page.mouse.move(rect['x']+rect['width']*.5,rect['y']+rect['height']*.5)
                    page.mouse.down()
                    page.mouse.move(rect['x']+rect['width']*.8,rect['y']+rect['height']*.2,steps=4)
                    page.mouse.up()
                    assert int(joy.get_by_label('Horizontal position').input_value())>60
                    assert int(joy.get_by_label('Vertical position').input_value())>60
                    pad.press('Home')
                    assert joy.get_by_role('status').inner_text()=='X 0 · Y 0'
                    turn=page.locator('tessera-image-turn')
                    turn.get_by_role('button',name='Rotate left').click()
                    assert turn.get_by_role('status').inner_text()=='270° rotation'
                    assert turn.locator('.photo').evaluate("(e)=>e.style.getPropertyValue('--angle')")=='-90deg'
                    turn.get_by_role('button',name='Rotate right').click()
                    turn.get_by_role('button',name='Rotate right').click()
                    assert turn.get_by_role('status').inner_text()=='90° rotation'
                    turn.get_by_role('button',name='Reset rotation').click()
                    assert turn.get_by_role('status').inner_text()=='0° rotation'
                    direction=page.locator('tessera-text-direction')
                    assert direction.get_by_role('status').inner_text()=='Auto: LTR'
                    direction.get_by_label('Preview text').fill('مرحبا بالعالم')
                    assert direction.get_by_role('status').inner_text()=='Auto: RTL'
                    direction.get_by_label('Text direction').select_option('ltr')
                    assert direction.get_by_role('status').inner_text()=='Explicit: LTR'
                    direction.get_by_label('Text direction').select_option('rtl')
                    assert direction.locator('.sample').evaluate("(e)=>getComputedStyle(e).direction")=='rtl'
                if len(catalog)>=48:
                    frac=page.locator('tessera-fraction-wheel')
                    assert frac.get_by_role('status').inner_text()=='1/4 = 1/4 · 25.0%'
                    frac.get_by_label('Total parts').select_option('8')
                    n=frac.get_by_label('Selected parts')
                    n.press('Home')
                    assert frac.get_by_role('status').inner_text()=='0/8 = 0/1 · 0.0%'
                    for _ in range(4):n.press('ArrowRight')
                    assert frac.get_by_role('status').inner_text()=='4/8 = 1/2 · 50.0%'
                    assert frac.locator('.fill').evaluate("(e)=>e.style.getPropertyValue('--sweep')")=='180deg'
                    n.press('End')
                    assert frac.get_by_role('status').inner_text()=='8/8 = 1/1 · 100.0%'
                    frac.get_by_label('Total parts').select_option('3')
                    assert frac.get_by_role('status').inner_text()=='3/3 = 1/1 · 100.0%'
                    angle=page.locator('tessera-angle-converter')
                    assert angle.get_by_role('status').inner_text()=='90° · 1.5708 rad'
                    angle.get_by_role('button',name='180°',exact=True).click()
                    assert angle.get_by_role('status').inner_text()=='180° · 3.1416 rad'
                    angle.get_by_role('slider').press('Home')
                    assert angle.get_by_role('status').inner_text()=='0° · 0.0000 rad'
                    code=page.locator('tessera-stock-code')
                    code.get_by_role('textbox').fill(' ab-12 ')
                    assert code.get_by_role('status').inner_text()=='AB12 · valid'
                    assert code.get_by_role('textbox').input_value()=='AB12'
                    code.get_by_role('textbox').fill('12ab')
                    assert code.get_by_role('status').inner_text()=='Invalid stock code'
                    code.get_by_role('textbox').fill('')
                    assert code.get_by_role('status').inner_text()=='Enter two letters + two digits'
                if len(catalog)>=51:
                    time=page.locator('tessera-time-offset')
                    time.get_by_label('UTC reference time').fill('23:30')
                    assert time.get_by_role('status').inner_text()=='23:30 → 05:00 · Next day'
                    time.get_by_label('UTC reference time').fill('02:15')
                    time.get_by_label('Fixed UTC offset').select_option('-480')
                    assert time.get_by_role('status').inner_text()=='02:15 → 18:15 · Previous day'
                    time.get_by_label('Fixed UTC offset').select_option('0')
                    assert time.get_by_role('status').inner_text()=='02:15 → 02:15 · Same day'
                    fit=page.locator('tessera-image-fit')
                    assert fit.get_by_role('status').inner_text()=='Contain · Center'
                    fit.get_by_label('Image fit').select_option('cover')
                    fit.get_by_label('Image anchor').select_option('100%')
                    assert fit.get_by_role('status').inner_text()=='Cover · Bottom'
                    assert fit.locator('.portrait').evaluate("(e)=>getComputedStyle(e).objectFit")=='cover'
                    fit.get_by_label('Image fit').select_option('fill')
                    assert fit.locator('.portrait').evaluate("(e)=>getComputedStyle(e).objectFit")=='fill'
                    fit.get_by_label('Image fit').select_option('contain')
                    assert fit.get_by_role('status').inner_text()=='Contain · Bottom'
                    duration=page.locator('tessera-duration-convert')
                    assert duration.get_by_role('status').inner_text()=='5400 s · 1h 30m 0s'
                    duration.get_by_label('Duration unit').select_option('1')
                    assert duration.get_by_role('status').inner_text()=='90 s · 0h 1m 30s'
                    duration.get_by_label('Duration value').fill('2')
                    duration.get_by_label('Duration unit').select_option('3600')
                    assert duration.get_by_role('status').inner_text()=='7200 s · 2h 0m 0s'
                    duration.get_by_label('Duration value').fill('-1')
                    assert duration.get_by_role('status').inner_text()=='Enter a whole value 0–9999'
                if len(catalog)>=54:
                    rep=page.locator('tessera-text-replace')
                    rep.get_by_role('button',name='Replace all').click()
                    assert rep.get_by_role('status').inner_text()=='2 matches replaced'
                    assert rep.locator('.after').inner_text()=='coral tile, coral glaze'
                    rep.get_by_role('button',name='Undo').click()
                    assert rep.locator('.before').inner_text()=='blue tile, blue glaze'
                    assert rep.locator('.after').inner_text()=='—'
                    rep.get_by_label('Original text').fill('a.b.c')
                    rep.get_by_label('Find literal text').fill('.')
                    rep.get_by_label('Replacement text').fill('-')
                    rep.get_by_role('button',name='Replace all').click()
                    assert rep.locator('.after').inner_text()=='a-b-c'
                    gd=page.locator('tessera-grid-density')
                    gd.get_by_role('button',name='2 columns').click()
                    assert gd.get_by_role('status').inner_text()=='2 columns · 3 rows'
                    assert gd.locator('.grid').evaluate("(e)=>getComputedStyle(e).gridTemplateColumns.split(' ').length")==2
                    gd.get_by_role('button',name='4 columns').click()
                    assert gd.get_by_role('status').inner_text()=='4 columns · 2 rows'
                    assert gd.locator('.grid').evaluate("(e)=>getComputedStyle(e).gridTemplateColumns.split(' ').length")==4
                    scr=page.locator('tessera-numeric-scrub')
                    handle=scr.get_by_role('slider',name='Scrub value')
                    handle.press('ArrowRight')
                    assert scr.get_by_role('status').inner_text()=='501 / 1000'
                    handle.press('Shift+ArrowLeft')
                    assert scr.get_by_role('status').inner_text()=='491 / 1000'
                    handle.press('End')
                    assert scr.get_by_role('status').inner_text()=='1000 / 1000'
                    handle.press('Home')
                    assert scr.get_by_role('status').inner_text()=='0 / 1000'
                    num=scr.get_by_label('Exact value')
                    num.fill('500')
                    num.press('Tab')
                    assert scr.get_by_role('status').inner_text()=='500 / 1000'
                    handle.scroll_into_view_if_needed()
                    handle.wait_for(state='visible')
                    r=handle.bounding_box()
                    px,py=r['x']+r['width']/2,r['y']+r['height']/2
                    page.mouse.move(px,py)
                    page.mouse.down()
                    page.mouse.move(px+20,py,steps=4)
                    assert int(handle.get_attribute('aria-valuenow'))>500
                    page.mouse.move(px,py,steps=4)
                    page.mouse.up()
                    assert handle.get_attribute('aria-valuenow')=='500'
                if len(catalog)>=57:
                    book=page.locator('tessera-bookmark-rack')
                    assert book.get_by_role('status').inner_text()=='0 saved · page 1 of 3'
                    book.get_by_role('button',name='Bookmark current page').click()
                    book.get_by_role('button',name='Next page').click()
                    book.get_by_role('button',name='Bookmark current page').click()
                    assert book.get_by_role('status').inner_text()=='2 saved · page 2 of 3'
                    book.get_by_role('button',name='Go to Glaze notes bookmark').click()
                    assert book.get_by_role('status').inner_text()=='2 saved · page 1 of 3'
                    book.get_by_role('button',name='Bookmark current page').click()
                    assert book.get_by_role('status').inner_text()=='1 saved · page 1 of 3'
                    assert book.get_by_role('button',name='Go to Glaze notes bookmark').is_disabled()
                    indent=page.locator('tessera-paragraph-indent')
                    indent.get_by_label('First-line indent').press('End')
                    assert indent.get_by_role('status').inner_text()=='48 px first-line indent'
                    assert indent.locator('.proof').evaluate("(e)=>e.style.getPropertyValue('--indent')")=='48px'
                    indent.get_by_label('Paragraph text').fill('Ceramic studio')
                    assert indent.locator('.proof').inner_text()=='Ceramic studio'
                    indent.get_by_label('First-line indent').press('Home')
                    assert indent.get_by_role('status').inner_text()=='0 px first-line indent'
                    scale=page.locator('tessera-scale-gauge')
                    assert scale.get_by_role('status').inner_text()=='100% · 120 mm'
                    scale.get_by_label('Print scale').press('Home')
                    assert scale.get_by_role('status').inner_text()=='25% · 30 mm'
                    scale.get_by_label('Print scale').press('End')
                    assert scale.get_by_role('status').inner_text()=='200% · 240 mm'
                    scale.get_by_label('Base millimeters').fill('75')
                    assert scale.get_by_role('status').inner_text()=='200% · 150 mm'
                    scale.get_by_label('Base millimeters').fill('0')
                    assert scale.get_by_role('status').inner_text()=='Enter 1–10000 mm'
                if len(catalog)>=60:
                    seq=page.locator('tessera-page-sequence')
                    assert seq.get_by_role('status').inner_text()=='4 pages · 1, 3, 4, 5'
                    seq.get_by_role('textbox').fill('7-9,8,1')
                    assert seq.get_by_role('status').inner_text()=='4 pages · 1, 7, 8, 9'
                    seq.get_by_role('textbox').fill('9-2')
                    assert seq.get_by_role('status').inner_text()=='Enter valid page ranges (1–99)'
                    bleed=page.locator('tessera-print-bleed')
                    assert bleed.get_by_role('status').inner_text()=='126 × 86 mm including bleed'
                    bleed.get_by_label('Bleed width').fill('0')
                    assert bleed.get_by_role('status').inner_text()=='120 × 80 mm including bleed'
                    bleed.get_by_label('Trim width').fill('0')
                    assert bleed.get_by_role('status').inner_text()=='Enter valid trim and bleed sizes'
                    base=page.locator('tessera-number-base')
                    assert base.get_by_role('status').inner_text()=='Base 2: 11111111'
                    base.get_by_label('Destination base').select_option('10')
                    assert base.get_by_role('status').inner_text()=='Base 10: 255'
                    base.get_by_label('Source base').select_option('2')
                    assert base.get_by_role('status').inner_text()=='Invalid digits for base 2'
                    base.get_by_label('Number input').fill('101010')
                    assert base.get_by_role('status').inner_text()=='Base 10: 42'
                    base.get_by_label('Source base').select_option('16')
                    base.get_by_label('Number input').fill('FFFFFFFFFFFFFFFF')
                    assert base.get_by_role('status').inner_text()=='Base 10: 18446744073709551615'
                if len(catalog)>=63:
                    reveal=page.locator('tessera-sample-reveal')
                    assert reveal.get_by_label('Practice code').get_attribute('type')=='password'
                    reveal.get_by_role('button',name='Reveal sample').click()
                    assert reveal.get_by_label('Practice code').get_attribute('type')=='text'
                    assert reveal.get_by_role('status').inner_text()=='Sample visible'
                    reveal.get_by_role('button',name='Hide sample').click()
                    assert reveal.get_by_label('Practice code').get_attribute('type')=='password'
                    quarter=page.locator('tessera-quarter-calendar')
                    assert quarter.get_by_role('status').inner_text()=='Q1 2024 · 91 days'
                    quarter.get_by_role('button',name='Previous quarter').click()
                    assert quarter.get_by_role('status').inner_text()=='Q4 2023 · 92 days'
                    quarter.get_by_role('button',name='Next quarter').click()
                    quarter.get_by_label('Calendar year').fill('2023')
                    assert quarter.get_by_role('status').inner_text()=='Q1 2023 · 90 days'
                    quarter.get_by_label('Calendar year').fill('1900')
                    quarter.get_by_role('button',name='Previous quarter').click()
                    assert quarter.get_by_role('status').inner_text()=='Q1 1900 · 90 days'
                    theme=page.locator('tessera-day-night-theme')
                    assert theme.locator('.preview').evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgb(255, 249, 237)'
                    theme.get_by_role('switch').click()
                    assert theme.get_by_role('status').inner_text()=='Night palette'
                    theme.locator('.preview').evaluate('(e)=>Promise.all(e.getAnimations().map(a=>a.finished))')
                    assert theme.locator('.preview').evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgb(25, 50, 88)'
                    theme.get_by_role('switch').press('Space')
                    assert theme.get_by_role('status').inner_text()=='Day palette'
                if len(catalog)>=66:
                    watch=page.locator('tessera-ceramic-stopwatch')
                    assert watch.get_by_role('status').inner_text()=='0.00 s'
                    watch.get_by_role('button',name='Start').click()
                    page.wait_for_function("parseFloat(document.querySelector('tessera-ceramic-stopwatch').shadowRoot.querySelector('output').textContent)>=0.10")
                    watch.get_by_role('button',name='Pause').click()
                    assert float(watch.get_by_role('status').inner_text().split()[0])>=0.10
                    watch.get_by_role('button',name='Reset time').click()
                    assert watch.get_by_role('status').inner_text()=='0.00 s'
                    overlap=page.locator('tessera-set-overlap')
                    assert overlap.get_by_role('status').inner_text()=='1 shared · blue'
                    overlap.get_by_label('Set A').fill('a,a,b,c')
                    overlap.get_by_label('Set B').fill('b,a,a,d')
                    assert overlap.get_by_role('status').inner_text()=='2 shared · a, b'
                    overlap.get_by_label('Set B').fill('d')
                    assert overlap.get_by_role('status').inner_text()=='0 shared · none'
                    master=page.locator('tessera-master-check')
                    master.get_by_role('checkbox',name='Prepare clay').check()
                    assert master.get_by_role('checkbox',name='Select all').evaluate('(el)=>el.indeterminate')
                    master.get_by_role('checkbox',name='Select all').click()
                    assert master.get_by_role('status').inner_text()=='3 of 3 selected'
                    master.get_by_role('checkbox',name='Select all').press('Space')
                    assert master.get_by_role('status').inner_text()=='0 of 3 selected'
                if len(catalog)>=69:
                    temp=page.locator('tessera-temperature-unit')
                    assert temp.get_by_role('status').inner_text()=='20.00 °C · 68.00 °F · 293.15 K'
                    temp.get_by_label('Temperature unit').select_option('F')
                    temp.get_by_label('Temperature value').fill('32')
                    assert temp.get_by_role('status').inner_text()=='0.00 °C · 32.00 °F · 273.15 K'
                    temp.get_by_label('Temperature unit').select_option('K')
                    temp.get_by_label('Temperature value').fill('-1')
                    assert temp.get_by_role('status').inner_text()=='Enter a temperature at or above absolute zero'
                    temp.get_by_label('Temperature value').fill('0')
                    assert temp.get_by_role('status').inner_text()=='-273.15 °C · -459.67 °F · 0.00 K'
                    leading=page.locator('tessera-line-height')
                    leading.get_by_role('slider').press('End')
                    assert leading.get_by_role('status').inner_text()=='2.5 · 40.0 px'
                    leading.locator('.proof').evaluate('(e)=>Promise.all(e.getAnimations().map(a=>a.finished))')
                    assert leading.locator('.proof').evaluate('(e)=>getComputedStyle(e).lineHeight')=='40px'
                    leading.get_by_role('slider').press('Home')
                    assert leading.get_by_role('status').inner_text()=='1.0 · 16.0 px'
                    stamp=page.locator('tessera-case-stamp')
                    stamp.get_by_role('textbox').fill('Café  ÉDITION')
                    stamp.get_by_role('button',name='UPPER').click()
                    assert stamp.get_by_role('status').inner_text()=='CAFÉ  ÉDITION'
                    stamp.get_by_role('button',name='lower').click()
                    assert stamp.get_by_role('status').inner_text()=='café  édition'
                    stamp.get_by_role('button',name='Title Case').click()
                    assert stamp.get_by_role('status').inner_text()=='Café  Édition'
                if len(catalog)>=72:
                    rate=page.locator('tessera-ceramic-rating')
                    rate.get_by_role('radio',name='3 stars').check()
                    assert rate.get_by_role('status').inner_text()=='3 / 5 stars'
                    rate.get_by_role('radio',name='3 stars').press('ArrowRight')
                    assert rate.get_by_role('status').inner_text()=='4 / 5 stars'
                    rate.get_by_role('button',name='Clear rating').click()
                    assert rate.get_by_role('status').inner_text()=='Not rated'
                    accordion=page.locator('tessera-ceramic-accordion')
                    accordion.get_by_role('button',name='Clay',exact=True).click()
                    assert accordion.get_by_role('status').inner_text()=='Clay · Shape and dry'
                    accordion.get_by_role('button',name='Glaze',exact=True).click()
                    assert accordion.get_by_role('status').inner_text()=='Glaze · Apply the finish'
                    assert accordion.get_by_role('button',name='Open Clay').get_attribute('aria-expanded')=='false'
                    accordion.get_by_role('button',name='Glaze',exact=True).click()
                    assert accordion.get_by_role('status').inner_text()=='All panels closed'
                    menu=page.locator('tessera-context-stamp')
                    menu.get_by_role('button',name='Open alignment menu').click(button='right')
                    assert menu.get_by_role('menu').is_visible()
                    menu.get_by_role('menuitem',name='Align left').click()
                    assert menu.get_by_role('status').inner_text()=='Aligned left'
                    assert menu.locator('.proof').evaluate('(e)=>getComputedStyle(e).textAlign')=='left'
                    menu.get_by_role('button',name='Open alignment menu').press('Shift+F10')
                    menu.get_by_role('menuitem',name='Align left').press('ArrowDown')
                    menu.get_by_role('menuitem',name='Align center').press('Enter')
                    assert menu.get_by_role('status').inner_text()=='Aligned center'
                    menu.get_by_role('button',name='Open alignment menu').click()
                    menu.get_by_role('menuitem',name='Align left').press('Escape')
                    assert not menu.get_by_role('menu').is_visible()
                if len(catalog)>=75:
                    border=page.locator('tessera-border-proof')
                    border.get_by_label('Border style').select_option('dashed')
                    border.get_by_role('slider').press('End')
                    assert border.get_by_role('status').inner_text()=='12px dashed'
                    border.locator('.proof').evaluate('(e)=>Promise.all(e.getAnimations().map(a=>a.finished))')
                    assert border.locator('.proof').evaluate('(e)=>getComputedStyle(e).borderTopWidth')=='12px'
                    assert border.locator('.proof').evaluate('(e)=>getComputedStyle(e).borderTopStyle')=='dashed'
                    border.get_by_role('slider').press('Home')
                    assert border.get_by_role('status').inner_text()=='1px dashed'
                    size=page.locator('tessera-file-size-unit')
                    assert size.get_by_role('status').inner_text()=='1.00 MiB'
                    size.get_by_label('File size units').select_option('1000')
                    assert size.get_by_role('status').inner_text()=='1.05 MB'
                    size.get_by_label('Byte count').fill('0')
                    assert size.get_by_role('status').inner_text()=='0 B'
                    size.get_by_label('Byte count').fill('-1')
                    assert size.get_by_role('status').inner_text()=='Enter 1–24 digits of nonnegative bytes'
                    bits=page.locator('tessera-bit-tile')
                    bits.get_by_role('checkbox',name='Bit 9').check()
                    bits.get_by_role('checkbox',name='Bit 0').check()
                    assert bits.get_by_role('status').inner_text()=='1000000001 · 513'
                    bits.get_by_role('checkbox',name='Bit 9').press('Space')
                    assert bits.get_by_role('status').inner_text()=='0000000001 · 1'
                    bits.get_by_role('button',name='Clear bits').click()
                    assert bits.get_by_role('status').inner_text()=='0000000000 · 0'
                if len(catalog)>=78:
                    palette=page.locator('tessera-palette-swap')
                    assert palette.get_by_role('status').inner_text()=='#244A96 on #FFF9ED'
                    palette.get_by_role('button',name='Swap colors').click()
                    assert palette.get_by_role('status').inner_text()=='#FFF9ED on #244A96'
                    palette.locator('.proof').evaluate('(e)=>Promise.all(e.getAnimations().map(a=>a.finished))')
                    assert palette.locator('.proof').evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgb(36, 74, 150)'
                    palette.get_by_role('button',name='Swap colors').click()
                    assert palette.get_by_role('status').inner_text()=='#244A96 on #FFF9ED'
                    font=page.locator('tessera-font-weight')
                    font.get_by_role('slider').press('End')
                    assert font.get_by_role('status').inner_text()=='Font weight 900'
                    assert font.locator('.proof').evaluate('(e)=>getComputedStyle(e).fontWeight')=='900'
                    font.get_by_role('slider').press('Home')
                    assert font.get_by_role('status').inner_text()=='Font weight 100'
                    limit=page.locator('tessera-text-limit')
                    limit.get_by_role('textbox').fill('A👩‍🎨éB🇮🇳Z')
                    limit.get_by_role('slider').press('Home')
                    assert limit.get_by_role('status').inner_text()=='6 graphemes · 5 shown · limit 5'
                    assert limit.locator('.sample').inner_text()=='A👩‍🎨éB🇮🇳'
                    limit.get_by_role('slider').press('End')
                    assert limit.locator('.sample').inner_text()=='A👩‍🎨éB🇮🇳Z'
                if len(catalog)>=81:
                    digits=page.locator('tessera-digit-entry')
                    digits.get_by_label('Demo digit 1').fill('0123')
                    assert digits.get_by_role('status').inner_text()=='4 digits entered · demo ready'
                    assert digits.get_by_label('Demo digit 1').input_value()=='0'
                    assert digits.get_by_label('Demo digit 4').input_value()=='3'
                    digits.get_by_label('Demo digit 4').press('Backspace')
                    assert digits.get_by_role('status').inner_text()=='3 of 4 digits entered'
                    digits.get_by_role('button',name='Clear digits').click()
                    assert digits.get_by_role('status').inner_text()=='0 of 4 digits entered'
                    sl=page.locator('tessera-text-slice')
                    assert sl.locator('.sample').inner_text()=='Ceramic'
                    sl.get_by_label('Slice text').fill('A👩‍🎨éB')
                    sl.get_by_label('Slice start').press('Home')
                    sl.get_by_label('Slice end').press('End')
                    assert sl.locator('.sample').inner_text()=='A👩‍🎨éB'
                    sl.get_by_label('Slice end').press('Home')
                    assert sl.locator('.sample').inner_text()=='Empty selection'
                    countdown=page.locator('tessera-ceramic-countdown')
                    countdown.get_by_label('Countdown seconds').fill('1')
                    countdown.get_by_role('button',name='Start').click()
                    countdown.locator('[role=status]').wait_for()
                    page.wait_for_function("document.querySelector('tessera-ceramic-countdown').shadowRoot.querySelector('[role=status]').textContent==='Finished'",timeout=4000)
                    assert countdown.locator('output').inner_text()=='0.0 s'
                    countdown.get_by_role('button',name='Reset timer').click()
                    assert countdown.locator('output').inner_text()=='1.0 s'
                    assert countdown.locator('[role=status]').text_content()=='Ready'
                if len(catalog)>=84:
                    cols=page.locator('tessera-column-visibility')
                    cols.get_by_role('checkbox',name='Show Qty').uncheck()
                    assert cols.get_by_role('status').inner_text()=='2 of 3 columns shown'
                    assert cols.get_by_role('columnheader',name='Qty').count()==0
                    cols.get_by_role('checkbox',name='Show Finish').uncheck()
                    assert cols.get_by_role('status').inner_text()=='1 of 3 columns shown'
                    cols.get_by_role('checkbox',name='Show Tile').click()
                    assert cols.get_by_role('checkbox',name='Show Tile').is_checked()
                    cols.get_by_role('checkbox',name='Show Qty').check()
                    assert cols.get_by_role('status').inner_text()=='2 of 3 columns shown'
                    priorities=page.locator('tessera-priority-lift')
                    priorities.get_by_role('button',name='Move up').click()
                    assert priorities.get_by_role('status').inner_text()=='Glaze → Shape → Fire'
                    priorities.get_by_role('button',name='Move down').click()
                    assert priorities.get_by_role('status').inner_text()=='Shape → Glaze → Fire'
                    priorities.get_by_role('button',name='Fire').click()
                    priorities.get_by_role('button',name='Move up').click()
                    assert priorities.get_by_role('status').inner_text()=='Shape → Fire → Glaze'
                    finder=page.locator('tessera-phrase-finder')
                    assert finder.get_by_role('status').inner_text()=='Match 1 of 3'
                    finder.get_by_role('button',name='Previous').click()
                    assert finder.get_by_role('status').inner_text()=='Match 3 of 3'
                    finder.get_by_role('button',name='Next').click()
                    assert finder.get_by_role('status').inner_text()=='Match 1 of 3'
                    finder.get_by_role('searchbox').fill('not here')
                    assert finder.get_by_role('status').inner_text()=='No match'
                if len(catalog)>=87:
                    motion_control=page.locator('tessera-motion-duration')
                    motion_control.get_by_role('button',name='Slow').click()
                    assert motion_control.get_by_role('status').inner_text()=='1000 ms · Left'
                    actual=motion_control.locator('.token').evaluate('(e)=>getComputedStyle(e).transitionDuration')
                    assert actual==('0s' if motion=='reduce' else '1s')
                    motion_control.get_by_role('button',name='Move right').click()
                    assert motion_control.get_by_role('status').inner_text()=='1000 ms · Right'
                    motion_control.get_by_role('button',name='Move left').click()
                    assert motion_control.get_by_role('status').inner_text()=='1000 ms · Left'
                    bearing=page.locator('tessera-bearing-snap')
                    bearing.get_by_label('Bearing degrees').fill('136')
                    assert bearing.get_by_role('status').inner_text()=='136° · SE'
                    bearing.get_by_role('button',name='Snap 45°').click()
                    assert bearing.get_by_role('status').inner_text()=='135° · SE'
                    bearing.get_by_label('Bearing degrees').fill('359')
                    bearing.get_by_role('button',name='Snap 45°').click()
                    assert bearing.get_by_role('status').inner_text()=='0° · N'
                    draft=page.locator('tessera-local-draft')
                    draft.get_by_role('textbox').fill('sample clay note')
                    draft.get_by_role('button',name='Save locally').click()
                    assert draft.get_by_role('status').inner_text()=='Draft saved on this browser'
                    assert page.evaluate("localStorage.getItem('tessera:local-draft:demo')")=='sample clay note'
                    draft.get_by_role('textbox').fill('another note')
                    draft.get_by_role('button',name='Restore').click()
                    assert draft.get_by_role('textbox').input_value()=='sample clay note'
                    draft.get_by_role('button',name='Delete saved').click()
                    assert page.evaluate("localStorage.getItem('tessera:local-draft:demo')") is None
                if len(catalog)>=90:
                    date_format=page.locator('tessera-date-format')
                    assert date_format.get_by_role('status').inner_text()=='2024-02-29'
                    date_format.get_by_role('button',name='Long').click()
                    assert date_format.get_by_role('status').inner_text()=='29 February 2024'
                    date_format.get_by_role('button',name='Numeric').click()
                    assert date_format.get_by_role('status').inner_text()=='29/02/2024'
                    date_format.get_by_label('Date to format').fill('2023-12-31')
                    assert date_format.get_by_role('status').inner_text()=='31/12/2023'
                    area=page.locator('tessera-tile-area')
                    assert area.get_by_role('status').inner_text()=='6 tiles · 600 cm² · 0.0600 m²'
                    area.get_by_label('Tile columns').fill('4')
                    area.get_by_label('Tile rows').fill('4')
                    area.get_by_label('Tile side').fill('25')
                    assert area.get_by_role('status').inner_text()=='16 tiles · 10000 cm² · 1.0000 m²'
                    area.get_by_label('Tile rows').fill('0')
                    assert area.get_by_role('status').inner_text()=='Enter columns/rows 1–4 and side 1–100 cm'
                    spacing=page.locator('tessera-letter-spacing')
                    spacing.get_by_role('slider').press('End')
                    assert spacing.get_by_role('status').inner_text()=='8 px letter spacing'
                    spacing.locator('.proof').evaluate('(e)=>Promise.all(e.getAnimations().map(a=>a.finished))')
                    assert spacing.locator('.proof').evaluate('(e)=>getComputedStyle(e).letterSpacing')=='8px'
                    spacing.get_by_role('slider').press('Home')
                    assert spacing.get_by_role('status').inner_text()=='-2 px letter spacing'
                if len(catalog)>=93:
                    lens=page.locator('tessera-image-zoom-lens')
                    lens.get_by_label('Lens x').press('End')
                    lens.get_by_label('Lens y').press('Home')
                    lens.get_by_label('Lens zoom').press('End')
                    assert lens.get_by_role('status').inner_text()=='80%, 20% · 3.00×'
                    assert lens.locator('.glass').evaluate('(e)=>getComputedStyle(e).backgroundSize')=='300% 300%'
                    lens.get_by_label('Lens zoom').press('Home')
                    assert lens.get_by_role('status').inner_text()=='80%, 20% · 1.50×'
                    surface=lens.locator('.stage');surface.scroll_into_view_if_needed();box=surface.bounding_box()
                    page.mouse.move(box['x']+box['width']*.25,box['y']+box['height']*.25)
                    page.mouse.down();page.mouse.move(box['x']+box['width']*.75,box['y']+box['height']*.75,steps=8);page.mouse.up()
                    assert lens.get_by_role('status').inner_text().startswith('75%, 75%')
                    page.mouse.move(box['x']+box['width']*.25,box['y']+box['height']*.25);page.mouse.down()
                    page.mouse.move(box['x']+box['width']*.75,box['y']+box['height']*.75,steps=8)
                    page.mouse.move(box['x']+box['width']*.25,box['y']+box['height']*.25,steps=8);page.mouse.up()
                    assert lens.get_by_role('status').inner_text().startswith('25%, 25%')
                    tags=page.locator('tessera-tag-combobox')
                    tags.get_by_role('combobox').fill('co')
                    tags.get_by_role('option',name='Cobalt').click()
                    assert tags.get_by_role('status').inner_text()=='1 of 3 tags selected'
                    tags.get_by_role('combobox').fill('cor')
                    tags.get_by_role('combobox').press('Enter')
                    assert tags.get_by_role('status').inner_text()=='2 of 3 tags selected'
                    tags.get_by_role('button',name='Remove Cobalt').click()
                    assert tags.get_by_role('status').inner_text()=='1 of 3 tags selected'
                    week=page.locator('tessera-week-pattern')
                    week.get_by_role('button',name='Weekdays').click()
                    assert week.get_by_role('status').inner_text()=='5 days · Mon, Tue, Wed, Thu, Fri'
                    week.get_by_role('button',name='Weekend').click()
                    assert week.get_by_role('status').inner_text()=='2 days · Sat, Sun'
                    week.get_by_role('checkbox',name='Sat').press('Space')
                    assert week.get_by_role('status').inner_text()=='1 day · Sun'
                    week.get_by_role('button',name='Clear').click()
                    assert week.get_by_role('status').inner_text()=='0 days · none'
                if len(catalog)>=96:
                    toast=page.locator('tessera-toast-shelf')
                    toast.get_by_role('button',name='Add notice').click()
                    toast.get_by_role('textbox').fill('Tile fired')
                    toast.get_by_role('button',name='Add notice').click()
                    assert toast.get_by_role('status').inner_text()=='2 of 2 notices · added'
                    assert not toast.get_by_role('button',name='Add notice').is_enabled()
                    toast.get_by_role('button',name='Dismiss first').click()
                    assert toast.get_by_role('status').inner_text()=='1 of 2 notices · dismissed'
                    toast.get_by_role('button',name='Undo dismissal').click()
                    assert toast.get_by_role('status').inner_text()=='2 of 2 notices · restored'
                    scroll=page.locator('tessera-scroll-meter')
                    assert scroll.locator('.track').bounding_box()['width']>5
                    scroll.get_by_role('slider').press('End')
                    assert scroll.get_by_role('status').inner_text()=='100% scrolled'
                    assert scroll.locator('.reading').evaluate('(e)=>Math.abs(e.scrollHeight-e.clientHeight-e.scrollTop)<2')
                    scroll.get_by_role('slider').press('Home')
                    assert scroll.get_by_role('status').inner_text()=='0% scrolled'
                    viewport=page.locator('tessera-viewport-stepper')
                    viewport.get_by_role('slider').press('Home')
                    page.wait_for_function("document.querySelector('tessera-viewport-stepper').shadowRoot.querySelector('output').textContent.endsWith('1 column')")
                    viewport.get_by_role('slider').press('End')
                    viewport.locator('.sample').evaluate('(e)=>Promise.all(e.getAnimations().map(a=>a.finished))')
                    width=viewport.locator('.sample').evaluate("(e)=>e.clientWidth-parseFloat(getComputedStyle(e).paddingLeft)-parseFloat(getComputedStyle(e).paddingRight)")
                    expected=2 if width>=158 else 1
                    assert viewport.locator('.items').evaluate("(e)=>getComputedStyle(e).gridTemplateColumns.split(' ').length")==expected
                    assert expected==2 or w==320
                if len(catalog)>=99:
                    seal=page.locator('tessera-hold-seal')
                    seal.get_by_role('button',name='Hold ceramic seal').press('Space')
                    assert seal.get_by_role('status').inner_text()=='Hold cancelled'
                    seal.get_by_role('button',name='Hold ceramic seal').press('Space',delay=800)
                    assert seal.get_by_role('status').inner_text()=='Seal applied'
                    seal.get_by_role('button',name='Undo seal').click()
                    assert seal.get_by_role('status').inner_text()=='Ready to seal'
                    confirm=page.locator('tessera-confirm-box')
                    confirm.get_by_role('button',name='Review local action').click()
                    assert confirm.get_by_role('dialog').is_visible()
                    confirm.get_by_role('button',name='Cancel').press('Escape')
                    assert not confirm.get_by_role('dialog').is_visible()
                    confirm.get_by_role('button',name='Review local action').click()
                    confirm.get_by_role('button',name='Confirm',exact=True).click()
                    page.wait_for_function("document.querySelector('tessera-confirm-box').shadowRoot.querySelector('output').textContent==='Local action confirmed'")
                    assert confirm.get_by_role('status').inner_text()=='Local action confirmed'
                    confirm.get_by_role('button',name='Undo confirmation').click()
                    assert confirm.get_by_role('status').inner_text()=='Not confirmed'
                    repeat=page.locator('tessera-repeat-knob')
                    repeat.get_by_role('button',name='Increase value').click()
                    assert repeat.get_by_role('status').inner_text()=='5 / 9'
                    repeat.get_by_role('button',name='Decrease value').press('Space')
                    assert repeat.get_by_role('status').inner_text()=='4 / 9'
                    repeat.get_by_role('button',name='Increase value').press('Space',delay=1000)
                    assert repeat.get_by_role('status').inner_text()=='9 / 9'
                if len(catalog)>=102:
                    crumbs=page.locator('tessera-breadcrumb-path')
                    crumbs.get_by_role('group',name='Current location children').get_by_role('button',name='Glazes').click()
                    crumbs.get_by_role('group',name='Current location children').get_by_role('button',name='Cobalt').click()
                    assert crumbs.get_by_role('status').inner_text()=='Studio / Glazes / Cobalt'
                    crumbs.get_by_role('navigation').get_by_role('button',name='Studio').click()
                    assert crumbs.get_by_role('status').inner_text()=='Studio'
                    tree=page.locator('tessera-branch-explorer')
                    tree.get_by_role('treeitem',name='Glazes').press('ArrowRight')
                    tree.get_by_role('treeitem',name='Cobalt').press('Enter')
                    assert tree.get_by_role('status').inner_text()=='Glazes / Cobalt'
                    tree.get_by_role('treeitem',name='Tools').press('ArrowRight')
                    assert tree.get_by_role('treeitem',name='Tools').get_attribute('aria-expanded')=='true'
                    tree.get_by_role('treeitem',name='Kiln').click()
                    assert tree.get_by_role('status').inner_text()=='Tools / Kiln'
                    carousel=page.locator('tessera-mural-carousel')
                    carousel.get_by_role('button',name='Next mural').click()
                    assert carousel.get_by_role('status').inner_text()=='2 / 2 · Dragonfly'
                    carousel.get_by_role('region').press('ArrowLeft')
                    assert carousel.get_by_role('status').inner_text()=='1 / 2 · Koi'
                    carousel.get_by_role('button',name='Previous mural').click()
                    assert carousel.get_by_role('status').inner_text()=='2 / 2 · Dragonfly'
                    surface=carousel.get_by_role('region');surface.scroll_into_view_if_needed();box=surface.bounding_box()
                    page.mouse.move(box['x']+box['width']*.75,box['y']+box['height']*.5);page.mouse.down()
                    page.mouse.move(box['x']+box['width']*.25,box['y']+box['height']*.5,steps=8);page.mouse.up()
                    assert carousel.get_by_role('status').inner_text()=='1 / 2 · Koi'
                    box=surface.bounding_box()
                    page.mouse.move(box['x']+box['width']*.25,box['y']+box['height']*.5);page.mouse.down()
                    page.mouse.move(box['x']+box['width']*.75,box['y']+box['height']*.5,steps=8);page.mouse.up()
                    assert carousel.get_by_role('status').inner_text()=='2 / 2 · Dragonfly'
                    box=surface.bounding_box()
                    page.mouse.move(box['x']+box['width']*.5,box['y']+box['height']*.5);page.mouse.down()
                    page.mouse.move(box['x']+box['width']*.53,box['y']+box['height']*.5,steps=2);page.mouse.up()
                    assert carousel.get_by_role('status').inner_text()=='2 / 2 · Dragonfly'
                if len(catalog)>=105:
                    styles=page.locator('tessera-format-switches')
                    styles.get_by_role('button',name='Bold').click()
                    styles.get_by_role('button',name='Italic').click()
                    assert styles.get_by_role('status').inner_text()=='bold, italic'
                    assert styles.locator('.proof').evaluate('(e)=>getComputedStyle(e).fontWeight')=='700'
                    assert styles.locator('.proof').evaluate('(e)=>getComputedStyle(e).fontStyle')=='italic'
                    styles.get_by_role('button',name='Bold').click()
                    assert styles.locator('.proof').evaluate('(e)=>getComputedStyle(e).fontWeight')=='400'
                    keypad=page.locator('tessera-number-keypad')
                    keypad.get_by_role('button',name='Digit 0').click()
                    keypad.get_by_role('button',name='Digit 7').click()
                    assert keypad.get_by_role('textbox').input_value()=='07'
                    keypad.get_by_role('button',name='Delete digit').click()
                    assert keypad.get_by_role('textbox').input_value()=='0'
                    keypad.get_by_role('button',name='Clear value').click()
                    assert keypad.get_by_role('status').inner_text()=='0 of 8 digits'
                    spinner=page.locator('tessera-task-spinner')
                    spinner.get_by_role('button',name='Start demo task').click()
                    spinner.get_by_role('button',name='Cancel task').click()
                    assert spinner.get_by_role('status').inner_text()=='Task cancelled'
                    assert spinner.get_by_role('progressbar').get_attribute('aria-valuenow')=='0'
                    spinner.get_by_role('button',name='Start demo task').click()
                    page.wait_for_function("document.querySelector('tessera-task-spinner').shadowRoot.querySelector('output').textContent==='Task complete'",timeout=5000)
                    assert spinner.get_by_role('progressbar').get_attribute('aria-valuenow')=='100'
                if len(catalog)>=108:
                    hue=page.locator('tessera-hue-dial')
                    hue.get_by_role('slider').press('End')
                    assert hue.get_by_role('status').inner_text()=='hsl(359 65% 50%)'
                    hue.get_by_role('slider').press('Home')
                    assert hue.get_by_role('status').inner_text()=='hsl(0 65% 50%)'
                    focus=page.locator('tessera-focus-ring')
                    focus.get_by_role('slider').press('End')
                    focus.get_by_role('button',name='Preview focus').click()
                    assert focus.get_by_role('status').inner_text()=='6 px · #244A96'
                    assert focus.get_by_label('Focus ring sample').evaluate('(e)=>getComputedStyle(e).outlineWidth')=='6px'
                    focus.get_by_role('slider').press('Home')
                    focus.get_by_role('button',name='Preview focus').click()
                    assert focus.get_by_label('Focus ring sample').evaluate('(e)=>getComputedStyle(e).outlineWidth')=='1px'
                    char=page.locator('tessera-character-map')
                    char.get_by_role('textbox').fill('AB')
                    char.get_by_role('textbox').press('Home')
                    char.get_by_role('button',name='Insert Omega').click()
                    assert char.get_by_role('textbox').input_value()=='ΩAB'
                    char.get_by_role('textbox').press('End')
                    char.get_by_role('button',name='Insert Lotus').click()
                    assert char.get_by_role('textbox').input_value()=='ΩAB🪷'
                if len(catalog)>=111:
                    tri=page.locator('tessera-tri-state-filter')
                    tri.get_by_role('radio',name='Include').check()
                    assert tri.get_by_role('status').inner_text()=='2 of 4 tiles · Gloss only'
                    assert tri.get_by_role('listitem').count()==2
                    tri.get_by_role('radio',name='Exclude').press('Space')
                    assert tri.get_by_role('status').inner_text()=='2 of 4 tiles · Matte only'
                    tri.get_by_role('radio',name='Ignore').check()
                    assert tri.get_by_role('status').inner_text()=='4 of 4 tiles · All'
                    allocation=page.locator('tessera-fixed-allocation')
                    allocation.get_by_role('slider').press('End')
                    assert allocation.get_by_role('status').inner_text()=='5 clay + 0 glaze = 5'
                    allocation.get_by_role('slider').press('Home')
                    assert allocation.get_by_role('status').inner_text()=='0 clay + 5 glaze = 5'
                    clamp=page.locator('tessera-text-clamp')
                    before=clamp.locator('.proof p').evaluate('(e)=>e.getBoundingClientRect().height')
                    clamp.get_by_role('button',name='Read full note').click()
                    assert clamp.get_by_role('status').inner_text()=='Full note visible'
                    assert clamp.locator('.proof p').evaluate('(e)=>e.getBoundingClientRect().height')>before
                    clamp.get_by_role('button',name='Clamp note').click()
                    assert clamp.get_by_role('status').inner_text()=='Two-line preview'
                if len(catalog)>=114:
                    slug=page.locator('tessera-slug-preview')
                    assert slug.get_by_role('status').inner_text()=='cafe-edition-2026'
                    slug.get_by_role('textbox').fill('  New   Tile!  ')
                    assert slug.get_by_role('status').inner_text()=='new-tile'
                    slug.get_by_role('textbox').fill('!!!')
                    assert slug.get_by_role('status').inner_text()=='Enter letters or digits'
                    matrix=page.locator('tessera-matrix-select')
                    matrix.get_by_role('button',name='Diagonal').click()
                    assert matrix.get_by_role('status').inner_text()=='3 / 9 · A1, B2, C3'
                    matrix.get_by_role('checkbox',name='Cell B2').press('Space')
                    assert matrix.get_by_role('status').inner_text()=='2 / 9 · A1, C3'
                    matrix.get_by_role('button',name='Select all').click()
                    assert matrix.get_by_role('checkbox').count()==9
                    matrix.get_by_role('button',name='Clear').click()
                    assert matrix.get_by_role('status').inner_text()=='0 / 9 · none'
                    ledger=page.locator('tessera-paste-ledger')
                    assert ledger.get_by_role('status').inner_text()=='2 rows × 2 columns loaded'
                    ledger.get_by_role('textbox').fill('A\tB\tC\n1\t2\t3')
                    ledger.get_by_role('button',name='Load tabular text').click()
                    assert ledger.get_by_role('status').inner_text()=='2 rows × 3 columns loaded'
                    assert ledger.get_by_role('cell').count()==6
                    ledger.get_by_role('textbox').fill('A\tB\n1')
                    ledger.get_by_role('button',name='Load tabular text').click()
                    assert ledger.get_by_role('status').inner_text()=='Invalid table · previous data retained'
                    assert ledger.get_by_role('cell').count()==6
                if len(catalog)>=117:
                    settings=page.locator('tessera-popover-settings')
                    settings.get_by_role('button',name='Open settings').click()
                    settings.get_by_role('checkbox',name='Show guides').check()
                    settings.get_by_role('button',name='Cancel').click()
                    assert settings.get_by_role('status').inner_text()=='Labels on · guides off'
                    settings.get_by_role('button',name='Open settings').click()
                    settings.get_by_role('checkbox',name='Show labels').uncheck()
                    settings.get_by_role('checkbox',name='Show guides').check()
                    settings.get_by_role('button',name='Apply').click()
                    assert settings.get_by_role('status').inner_text()=='Labels off · guides on'
                    slot=page.locator('tessera-slot-picker')
                    assert not slot.get_by_role('radio',name='09:30 unavailable').is_enabled()
                    slot.get_by_role('radio',name='10:00',exact=True).check()
                    assert slot.get_by_role('status').inner_text()=='10:00 selected · demo'
                    slot.get_by_role('button',name='Clear selection').click()
                    assert slot.get_by_role('status').inner_text()=='No slot selected'
                    decimal=page.locator('tessera-precision-step')
                    assert decimal.get_by_role('status').inner_text()=='1.24 · 2 decimals'
                    decimal.get_by_role('textbox').fill('-1.235')
                    assert decimal.get_by_role('status').inner_text()=='-1.24 · 2 decimals'
                    decimal.get_by_role('slider').press('End')
                    assert decimal.get_by_role('status').inner_text()=='-1.2350 · 4 decimals'
                    decimal.get_by_role('textbox').fill('not a decimal')
                    assert decimal.get_by_role('status').inner_text()=='Enter a valid decimal'
                if len(catalog)>=120:
                    pagesize=page.locator('tessera-page-size')
                    assert pagesize.get_by_role('status').inner_text()=='Page 1 of 3 · 3 per page'
                    pagesize.get_by_role('button',name='Next page').click()
                    assert pagesize.get_by_role('listitem').all_text_contents()==['Ivory Wave','Blue Iris','Honey Leaf']
                    pagesize.get_by_role('combobox',name='Page size').select_option('5')
                    assert pagesize.get_by_role('listitem').count()==5
                    pagesize.get_by_role('button',name='Next page').click()
                    assert pagesize.get_by_role('listitem').count()==2
                    assert not pagesize.get_by_role('button',name='Next page').is_enabled()
                    pagesize.get_by_role('button',name='Previous page').click()
                    assert pagesize.get_by_role('listitem').count()==5
                    facet=page.locator('tessera-facet-filter')
                    facet.get_by_role('combobox',name='Glaze').select_option('cobalt')
                    facet.get_by_role('combobox',name='Finish').select_option('matte')
                    assert facet.get_by_role('listitem').all_text_contents()==['Cobalt Wave']
                    assert facet.get_by_role('status').inner_text()=='1 of 4 tiles'
                    facet.get_by_role('button',name='Reset').click()
                    assert facet.get_by_role('listitem').count()==4
                    undo=page.locator('tessera-undo-clear')
                    undo.get_by_role('textbox').fill('Cobalt proof 🪷')
                    undo.get_by_role('button',name='Clear note').click()
                    assert undo.get_by_role('textbox').input_value()==''
                    undo.get_by_role('button',name='Undo clear').click()
                    assert undo.get_by_role('textbox').input_value()=='Cobalt proof 🪷'
                    assert not undo.get_by_role('button',name='Undo clear').is_enabled()
                if len(catalog)>=123:
                    err=page.locator('tessera-field-error-summary')
                    err.get_by_role('button',name='Check fields').click()
                    assert err.get_by_role('listitem').count()==3
                    err.get_by_role('button',name='Edition must be 1–99999').click()
                    assert err.get_by_role('textbox',name='Edition').evaluate('(e)=>e.getRootNode().activeElement===e')
                    err.get_by_role('textbox',name='Project name').fill('Tile workshop')
                    err.get_by_role('textbox',name='Edition').fill('12')
                    err.get_by_role('textbox',name='Contact email').fill('studio@example.com')
                    err.get_by_role('button',name='Check fields').click()
                    assert err.get_by_role('status').inner_text()=='All 3 fields valid · local only'
                    assert err.get_by_role('listitem').count()==0
                    opacity=page.locator('tessera-opacity-proof')
                    opacity.get_by_role('button',name='50%').click()
                    assert opacity.get_by_role('status').inner_text()=='50% · alpha 0.50'
                    page.wait_for_function("()=>Number(getComputedStyle(document.querySelector('tessera-opacity-proof').shadowRoot.querySelector('.flower')).opacity)===0.5")
                    opacity.get_by_role('slider').press('Home')
                    assert opacity.get_by_role('status').inner_text()=='0% · alpha 0.00'
                    opacity.get_by_role('slider').press('End')
                    assert opacity.get_by_role('status').inner_text()=='100% · alpha 1.00'
                    limit=page.locator('tessera-selection-limit')
                    for opt in ['Cobalt','Coral','Jade']:limit.get_by_role('checkbox',name=opt).check()
                    assert limit.get_by_role('status').inner_text()=='3 / 3 selected · limit reached'
                    assert not limit.get_by_role('checkbox',name='Amber').is_enabled()
                    limit.get_by_role('checkbox',name='Coral').uncheck()
                    limit.get_by_role('checkbox',name='Amber').check()
                    assert limit.get_by_role('status').inner_text()=='3 / 3 selected · limit reached'
                    limit.get_by_role('button',name='Clear selection').click()
                    assert limit.get_by_role('status').inner_text()=='0 / 3 selected'
                if len(catalog)>=126:
                    valid=page.locator('tessera-range-validator')
                    valid.get_by_role('spinbutton',name='Minimum').fill('90')
                    assert not valid.get_by_role('button',name='Apply range').is_enabled()
                    assert valid.get_by_role('status').inner_text()=='Invalid draft · saved 20–80'
                    valid.get_by_role('spinbutton',name='Maximum').fill('95')
                    valid.get_by_role('button',name='Apply range').click()
                    assert valid.get_by_role('status').inner_text()=='Saved 90–95'
                    valid.get_by_role('spinbutton',name='Minimum').fill('5')
                    valid.get_by_role('button',name='Restore saved').click()
                    assert valid.get_by_role('spinbutton',name='Minimum').input_value()=='90'
                    editor=page.locator('tessera-record-editor')
                    editor.get_by_role('button',name='Edit record').click()
                    editor.get_by_role('textbox',name='Title').fill('Revised')
                    editor.get_by_role('button',name='Cancel').click()
                    assert editor.get_by_role('textbox',name='Title').input_value()=='Cobalt Lotus'
                    editor.get_by_role('button',name='Edit record').click()
                    editor.get_by_role('textbox',name='Title').fill('Blue Iris')
                    editor.get_by_role('combobox',name='Finish').select_option('Satin')
                    editor.get_by_role('button',name='Save').click()
                    assert editor.get_by_role('status').inner_text()=='Blue Iris · Satin'
                    editor.get_by_role('combobox',name='Record').select_option('1')
                    assert editor.get_by_role('status').inner_text()=='Amber Fern · Matte'
                    editor.get_by_role('combobox',name='Record').select_option('0')
                    assert editor.get_by_role('status').inner_text()=='Blue Iris · Satin'
                    scope=page.locator('tessera-scope-search')
                    scope.get_by_role('searchbox').fill('clay')
                    assert scope.get_by_role('listitem').count()==2
                    scope.get_by_role('combobox',name='Search field').select_option('title')
                    assert scope.get_by_role('listitem').count()==0
                    scope.get_by_role('combobox',name='Search field').select_option('material')
                    assert scope.get_by_role('listitem').count()==2
                    scope.get_by_role('button',name='Reset search').click()
                    assert scope.get_by_role('listitem').count()==4
                if len(catalog)>=129:
                    overlap=page.locator('tessera-schedule-overlap')
                    assert overlap.get_by_role('status').inner_text()=='30 min overlap'
                    overlap.get_by_label('B start').fill('11:00')
                    assert overlap.get_by_role('status').inner_text()=='No overlap'
                    overlap.get_by_label('B start').fill('09:15')
                    assert overlap.get_by_role('status').inner_text()=='105 min overlap'
                    overlap.get_by_label('B end').fill('08:00')
                    assert overlap.get_by_role('status').inner_text()=='Enter valid same-day intervals'
                    rules=page.locator('tessera-rule-checklist')
                    rules.get_by_role('textbox').fill('abcdefgh')
                    assert rules.get_by_role('status').inner_text()=='1 / 3 rules passed'
                    rules.get_by_role('textbox').fill('Tile1234')
                    assert rules.get_by_role('status').inner_text()=='3 / 3 rules passed'
                    rules.get_by_role('textbox').fill('')
                    assert rules.get_by_role('status').inner_text()=='0 / 3 rules passed'
                    tpl=page.locator('tessera-template-fields')
                    assert tpl.locator('.result').inner_text()=='Hello Ari, your tile is ready.'
                    tpl.get_by_role('textbox',name='Name').fill('Mira')
                    assert tpl.locator('.result').inner_text()=='Hello Mira, your tile is ready.'
                    tpl.get_by_role('textbox',name='Template').fill('{{name}} / {{name}} / {{missing}}')
                    assert tpl.locator('.result').inner_text()=='Mira / Mira / {{missing}}'
                    assert tpl.get_by_role('status').inner_text()=='2 replaced · 1 unresolved'
                if len(catalog)>=132:
                    array=page.locator('tessera-field-array')
                    array.get_by_role('textbox',name='Material 2').fill('Coral')
                    array.get_by_role('button',name='Add field').click()
                    array.get_by_role('textbox',name='Material 3').fill('Ivory')
                    array.get_by_role('button',name='Remove material 2').click()
                    assert array.get_by_role('textbox',name='Material 2').input_value()=='Ivory'
                    array.get_by_role('button',name='Undo removal').click()
                    assert array.get_by_role('textbox',name='Material 2').input_value()=='Coral'
                    array.get_by_role('button',name='Add field').click()
                    assert not array.get_by_role('button',name='Add field').is_enabled()
                    preset=page.locator('tessera-date-presets')
                    assert preset.get_by_role('status').inner_text()=='2024-02-01 → 2024-02-29'
                    preset.get_by_role('button',name='Last 7 days').click()
                    assert preset.get_by_role('status').inner_text()=='2024-02-23 → 2024-02-29'
                    preset.get_by_role('button',name='Next 7 days').click()
                    assert preset.get_by_role('status').inner_text()=='2024-02-29 → 2024-03-06'
                    preset.get_by_role('button',name='This week').click()
                    assert preset.get_by_role('status').inner_text()=='2024-02-26 → 2024-03-03'
                    preset.get_by_label('Reference date').fill('2023-02-28')
                    preset.get_by_role('button',name='This month').click()
                    assert preset.get_by_role('status').inner_text()=='2023-02-01 → 2023-02-28'
                    focal=page.locator('tessera-image-focal-point')
                    focal.get_by_role('slider',name='Horizontal focal point').press('End')
                    focal.get_by_role('slider',name='Vertical focal point').press('Home')
                    assert focal.get_by_role('status').inner_text()=='100% horizontal · 0% vertical'
                    page.wait_for_function("()=>{const r=document.querySelector('tessera-image-focal-point').shadowRoot,c=r.querySelector('.crop').getBoundingClientRect(),i=r.querySelector('.garden').getBoundingClientRect();return Math.abs(i.right-c.right)<3&&Math.abs(i.top-c.top)<3}")
                    focal.get_by_role('button',name='Center image').click()
                    assert focal.get_by_role('status').inner_text()=='50% horizontal · 50% vertical'
                if len(catalog)>=135:
                    dep=page.locator('tessera-dependent-select')
                    dep.get_by_role('combobox',name='Item').select_option('Coral')
                    assert dep.get_by_role('status').inner_text()=='Glazes / Coral'
                    dep.get_by_role('combobox',name='Collection').select_option('tools')
                    assert dep.get_by_role('status').inner_text()=='Tools / Brush'
                    dep.get_by_role('combobox',name='Item').select_option('Kiln')
                    assert dep.get_by_role('status').inner_text()=='Tools / Kiln'
                    dep.get_by_role('button',name='Reset choice').click()
                    assert dep.get_by_role('status').inner_text()=='Glazes / Cobalt'
                    row=page.locator('tessera-row-range-select')
                    row.get_by_role('checkbox',name='Fern').click()
                    row.get_by_role('checkbox',name='Shell').click(modifiers=['Shift'])
                    assert row.get_by_role('status').inner_text()=='4 / 5 selected'
                    row.get_by_role('checkbox',name='Iris').press('Space')
                    assert row.get_by_role('status').inner_text()=='3 / 5 selected'
                    row.get_by_role('button',name='Clear selection').click()
                    assert row.get_by_role('status').inner_text()=='0 / 5 selected'
                    diff=page.locator('tessera-field-difference')
                    diff.get_by_role('textbox',name='Tile title').fill('Coral shell')
                    assert diff.get_by_role('status').inner_text()=='1 changed · Tile title'
                    diff.get_by_role('textbox',name='Finish').fill('Gloss')
                    assert diff.get_by_role('status').inner_text()=='2 changed · Tile title, Finish'
                    diff.get_by_role('button',name='Revert changes').click()
                    assert diff.get_by_role('textbox',name='Tile title').input_value()=='Cobalt iris'
                    diff.get_by_role('textbox',name='Finish').fill('Satin')
                    diff.get_by_role('button',name='Save baseline').click()
                    assert diff.get_by_role('status').inner_text()=='No changes'
                    diff.get_by_role('textbox',name='Finish').fill('Gloss')
                    diff.get_by_role('button',name='Revert changes').click()
                    assert diff.get_by_role('textbox',name='Finish').input_value()=='Satin'
                if len(catalog)>=138:
                    sticky=page.locator('tessera-sticky-column')
                    sticky.get_by_role('checkbox').check()
                    sticky.get_by_role('slider').press('End')
                    assert sticky.get_by_role('status').inner_text()=='Pinned · 100% scrolled'
                    assert sticky.get_by_role('columnheader',name='Tile').evaluate('(e)=>getComputedStyle(e).position')=='sticky'
                    sticky.get_by_role('checkbox').uncheck()
                    assert sticky.get_by_role('columnheader',name='Tile').evaluate('(e)=>getComputedStyle(e).position')=='static'
                    sticky.get_by_role('slider').press('Home')
                    assert sticky.get_by_role('status').inner_text()=='Unpinned · 0% scrolled'
                    brush=page.locator('tessera-range-brush')
                    assert brush.get_by_role('status').inner_text()=='Records 1–5 · total 104'
                    brush.get_by_role('slider',name='First record').press('End')
                    assert brush.get_by_role('status').inner_text()=='Records 5–5 · total 14'
                    brush.get_by_role('slider',name='Last record').press('Home')
                    assert brush.get_by_role('status').inner_text()=='Records 1–1 · total 12'
                    pattern=page.locator('tessera-stroke-pattern')
                    pattern.get_by_role('button',name='Dashed').click()
                    assert pattern.locator('path').get_attribute('stroke-dasharray')=='14 11'
                    pattern.get_by_role('slider',name='Stroke width').press('End')
                    assert pattern.locator('path').get_attribute('stroke-width')=='14'
                    pattern.get_by_role('button',name='Dotted').click()
                    assert pattern.locator('path').get_attribute('stroke-dasharray')=='1 19'
                    pattern.get_by_role('button',name='Solid').click()
                    assert pattern.locator('path').get_attribute('stroke-dasharray')=='none'
                if len(catalog)>=141:
                    snap=page.locator('tessera-snap-tile')
                    snap.get_by_role('button',name='Row 1, column 1').click()
                    assert snap.get_by_role('status').inner_text()=='Row 1 · column 1'
                    snap.get_by_role('button',name='Row 1, column 1').press('ArrowRight')
                    assert snap.get_by_role('status').inner_text()=='Row 1 · column 2'
                    snap.get_by_role('button',name='Row 1, column 2').press('ArrowDown')
                    assert snap.get_by_role('status').inner_text()=='Row 2 · column 2'
                    snap.get_by_role('button',name='Row 2, column 2').scroll_into_view_if_needed()
                    g=snap.locator('.grid').bounding_box()
                    page.mouse.move(g['x']+g['width']/2,g['y']+g['height']/2)
                    page.mouse.down()
                    page.mouse.move(g['x']+g['width']*.82,g['y']+g['height']*.82,steps=8)
                    page.mouse.up()
                    assert snap.get_by_role('status').inner_text()=='Row 3 · column 3'
                    scrubber=page.locator('tessera-motion-scrubber')
                    scrubber.get_by_role('slider').press('End')
                    assert scrubber.get_by_role('status').inner_text()=='100% · 1000 ms'
                    assert scrubber.locator('.carriage').evaluate('(e)=>e.getAnimations()[0].currentTime')==1000
                    scrubber.get_by_role('slider').press('Home')
                    assert scrubber.locator('.carriage').evaluate('(e)=>e.getAnimations()[0].currentTime')==0
                    lock=page.locator('tessera-lock-panel')
                    lock.get_by_role('textbox',name='Tile title').fill('Fern')
                    lock.get_by_role('switch').check()
                    assert not lock.get_by_role('textbox',name='Tile title').is_enabled()
                    lock.get_by_role('switch').uncheck()
                    assert lock.get_by_role('textbox',name='Tile title').input_value()=='Fern'
                if len(catalog)>=144:
                    timer=page.locator('tessera-interval-timer')
                    timer.get_by_role('button',name='Start').click()
                    page.wait_for_function("()=>document.querySelector('tessera-interval-timer').shadowRoot.querySelector('output').textContent==='Rest · round 1/2'",timeout=5000)
                    page.wait_for_function("()=>document.querySelector('tessera-interval-timer').shadowRoot.querySelector('output').textContent==='Work · round 2/2'",timeout=4000)
                    page.wait_for_function("()=>document.querySelector('tessera-interval-timer').shadowRoot.querySelector('output').textContent==='Complete'",timeout=6000)
                    timer.get_by_role('button',name='Reset timer').click()
                    assert timer.get_by_role('status').inner_text()=='Work · round 1/2'
                    order=page.locator('tessera-tab-order')
                    order.get_by_role('button',name='Clay',exact=True).click()
                    order.get_by_role('button',name='Move selected earlier').click()
                    assert order.get_by_role('status').inner_text()=='Clay → Glaze → Fire'
                    assert order.locator('.tabs button').all_text_contents()==['Clay','Glaze','Fire']
                    order.get_by_role('button',name='Clay',exact=True).press('Tab')
                    assert order.evaluate("(e)=>e.shadowRoot.activeElement.textContent")=='Glaze'
                    order.get_by_role('button',name='Move selected later').click()
                    assert order.locator('.tabs button').all_text_contents()==['Glaze','Clay','Fire']
                    lines=page.locator('tessera-line-compare')
                    assert lines.get_by_role('status').inner_text()=='1 removed · 1 added'
                    lines.get_by_role('textbox',name='Original lines').fill('A\nA\nB')
                    lines.get_by_role('textbox',name='Revised lines').fill('A\nB\nC')
                    assert lines.get_by_role('status').inner_text()=='1 removed · 1 added'
                    assert lines.locator('.diff li[data-kind=remove]').inner_text()=='− A'
                    assert lines.locator('.diff li[data-kind=add]').inner_text()=='+ C'
                if len(catalog)>=147:
                    drag=page.locator('tessera-drag-reorder')
                    drag.get_by_role('button',name='Reorder Fern').press('ArrowUp')
                    assert drag.locator('.rows li').evaluate_all("(es)=>es.map(e=>e.dataset.name)")==['Fern','Iris','Shell']
                    assert drag.evaluate("(e)=>e.shadowRoot.activeElement.getAttribute('aria-label')")=='Reorder Fern'
                    drag.get_by_role('button',name='Reorder Fern').press('ArrowDown')
                    assert drag.get_by_role('status').inner_text()=='Iris → Fern → Shell'
                    grip=drag.get_by_role('button',name='Reorder Iris')
                    grip.scroll_into_view_if_needed()
                    g=grip.bounding_box(); rows=drag.locator('.rows').bounding_box()
                    page.mouse.move(g['x']+g['width']/2,g['y']+g['height']/2)
                    page.mouse.down()
                    page.mouse.move(g['x']+g['width']/2,rows['y']+rows['height']*.95,steps=8)
                    page.mouse.up()
                    assert drag.locator('.rows li').evaluate_all("(es)=>es.map(e=>e.dataset.name)")==['Fern','Shell','Iris']
                    search=page.locator('tessera-expandable-search')
                    search.get_by_role('button',name='Open search').click()
                    assert search.evaluate("(e)=>e.shadowRoot.activeElement.getAttribute('aria-label')")=='Search tiles'
                    search.get_by_role('searchbox').fill('fern')
                    assert search.get_by_role('status').inner_text()=='1 / 5 matches'
                    search.get_by_role('searchbox').press('Escape')
                    assert search.get_by_role('status').inner_text()=='Search closed'
                    assert search.evaluate("(e)=>e.shadowRoot.activeElement.textContent")=='Open search'
                    note=page.locator('tessera-autosize-note')
                    box=note.get_by_role('textbox')
                    initial=box.bounding_box()['height']
                    box.fill(chr(10).join(['Line '+str(i) for i in range(8)]))
                    assert box.bounding_box()['height']>initial
                    box.fill('Short')
                    assert box.bounding_box()['height']<=initial+2
                if len(catalog)>=150:
                    ease=page.locator('tessera-easing-preview')
                    ease.get_by_role('combobox',name='Easing').select_option('ease-in-out')
                    ease.get_by_role('combobox',name='Duration').select_option('500')
                    assert ease.locator('.bird').evaluate('(e)=>e.getAnimations()[0].effect.getTiming().duration')==500
                    ease.get_by_role('button',name='Play forward').click()
                    page.wait_for_function("()=>document.querySelector('tessera-easing-preview').shadowRoot.querySelector('output').textContent==='At end'",timeout=4000)
                    assert ease.locator('.bird').evaluate('(e)=>e.getAnimations()[0].currentTime')==500
                    ease.get_by_role('button',name='Play reverse').click()
                    page.wait_for_function("()=>document.querySelector('tessera-easing-preview').shadowRoot.querySelector('output').textContent==='At start'",timeout=4000)
                    assert ease.locator('.bird').evaluate('(e)=>e.getAnimations()[0].currentTime')==0
                    gap=page.locator('tessera-grid-gap')
                    gap.get_by_role('slider',name='Column gap').press('End')
                    gap.get_by_role('slider',name='Row gap').press('Home')
                    assert gap.get_by_role('status').inner_text()=='24 px column · 0 px row'
                    assert gap.locator('.tiles').evaluate("(e)=>[getComputedStyle(e).columnGap,getComputedStyle(e).rowGap]")==['24px','0px']
                    gap.get_by_role('button',name='Equalize gaps').click()
                    assert gap.get_by_role('status').inner_text()=='24 px column · 24 px row'
                    pivot=page.locator('tessera-transform-origin')
                    pivot.get_by_role('combobox',name='Horizontal origin').select_option('0')
                    pivot.get_by_role('combobox',name='Vertical origin').select_option('100')
                    pivot.get_by_role('slider',name='Rotation degrees').press('End')
                    assert pivot.get_by_role('status').inner_text()=='0% 100% · 90°'
                    page.wait_for_function("()=>{const e=document.querySelector('tessera-transform-origin').shadowRoot.querySelector('.paddle'),o=getComputedStyle(e).transformOrigin.split(' ').map(parseFloat);return Math.abs(o[0])<.1&&Math.abs(o[1]-e.offsetHeight)<1}")
                    pivot.get_by_role('button',name='Reset origin').click()
                    assert pivot.get_by_role('status').inner_text()=='50% 50% · 0°'
                if len(catalog)>=153:
                    pivot=page.locator('tessera-transform-origin')
                    pivot.get_by_role('combobox',name='Horizontal origin').select_option('0')
                    pivot.get_by_role('combobox',name='Vertical origin').select_option('100')
                    pivot.get_by_role('slider',name='Rotation degrees').press('End')
                    page.wait_for_function("()=>{const r=document.querySelector('tessera-transform-origin').shadowRoot,e=r.querySelector('.paddle'),s=r.querySelector('.stage').getBoundingClientRect(),p=e.getBoundingClientRect();return getComputedStyle(e).transform.startsWith('matrix(0, 1')&&p.left>=s.left-1&&p.right<=s.right+1&&p.top>=s.top-1&&p.bottom<=s.bottom+1}")
                    pivot.get_by_role('button',name='Reset origin').click()
                    gradient=page.locator('tessera-gradient-angle')
                    gradient.get_by_role('slider',name='Gradient angle').press('End')
                    assert gradient.get_by_role('status').inner_text()=='360° · #205CA4 → #F2B454'
                    assert '360deg' in gradient.locator('.swatch').evaluate("(e)=>e.style.backgroundImage")
                    gradient.get_by_role('button',name='Swap colors').click()
                    assert gradient.get_by_role('status').inner_text()=='360° · #F2B454 → #205CA4'
                    shadow=page.locator('tessera-shadow-proof')
                    shadow.get_by_role('slider',name='Horizontal shadow').press('Home')
                    shadow.get_by_role('slider',name='Vertical shadow').press('End')
                    shadow.get_by_role('slider',name='Blur radius').press('End')
                    assert shadow.get_by_role('status').inner_text()=='-18 px x · 18 px y · 18 px blur'
                    assert '-18px 18px 18px' in shadow.locator('.medal').evaluate("(e)=>getComputedStyle(e).filter")
                    shadow.get_by_role('button',name='Remove shadow').click()
                    assert shadow.get_by_role('status').inner_text()=='0 px x · 0 px y · 0 px blur'
                    mask=page.locator('tessera-image-mask')
                    mask.get_by_role('button',name='Circle').click()
                    mask.get_by_role('slider',name='Mask size').press('Home')
                    assert mask.get_by_role('status').inner_text()=='Circle · 35%'
                    assert 'circle(17.5%' in mask.locator('.mural').evaluate("(e)=>e.style.clipPath")
                    mask.get_by_role('button',name='Diamond').click()
                    assert 'polygon(' in mask.locator('.mural').evaluate("(e)=>e.style.clipPath")
                if len(catalog)>=156:
                    nav=page.locator('tessera-grid-navigator')
                    nav.get_by_role('button',name='Tile 5',exact=True).press('ArrowRight')
                    assert nav.get_by_role('status').inner_text()=='Focus 6 · selected 5'
                    assert nav.get_by_role('button',name='Tile 6',exact=True).get_attribute('tabindex')=='0'
                    assert nav.get_by_role('button',name='Tile 5',exact=True).get_attribute('aria-pressed')=='true'
                    nav.get_by_role('button',name='Tile 6',exact=True).press('Space')
                    assert nav.get_by_role('status').inner_text()=='Focus 6 · selected 6'
                    nav.get_by_role('button',name='Tile 6',exact=True).press('Home')
                    assert nav.get_by_role('status').inner_text()=='Focus 1 · selected 6'
                    recent=page.locator('tessera-recent-search')
                    for term in ['iris','fern','shell','wave']:
                        recent.get_by_role('searchbox').fill(term)
                        recent.get_by_role('button',name='Search',exact=True).click()
                    assert recent.locator('.recent li').all_text_contents()==['wave','shell','fern']
                    recent.get_by_role('button',name='Repeat fern').click()
                    assert recent.locator('.recent li').all_text_contents()==['fern','wave','shell']
                    recent.get_by_role('button',name='Clear recents').click()
                    assert recent.get_by_role('status').inner_text()=='Recent searches cleared'
                    delta=page.locator('tessera-delta-gauge')
                    assert delta.get_by_role('status').inner_text()=='+30 · increase'
                    delta.get_by_role('button',name='Swap values').click()
                    assert delta.get_by_role('status').inner_text()=='-30 · decrease'
                    delta.get_by_role('spinbutton',name='Baseline').fill('-1000')
                    delta.get_by_role('spinbutton',name='Current').fill('1000')
                    assert delta.get_by_role('status').inner_text()=='+2000 · increase'
                    delta.get_by_role('spinbutton',name='Current').fill('1001')
                    assert not delta.get_by_role('button',name='Swap values').is_enabled()
                if len(catalog)>=159:
                    swipe=page.locator('tessera-swipe-confirm')
                    track=swipe.locator('.stage')
                    track.scroll_into_view_if_needed()
                    k=track.bounding_box()
                    page.mouse.move(k['x']+k['width']*.12,k['y']+k['height']*.55)
                    page.mouse.down()
                    page.mouse.move(k['x']+k['width']*.40,k['y']+k['height']*.55,steps=5)
                    page.mouse.up()
                    assert swipe.get_by_role('status').inner_text()=='Pending'
                    page.mouse.move(k['x']+k['width']*.12,k['y']+k['height']*.55)
                    page.mouse.down()
                    page.mouse.move(k['x']+k['width']*.94,k['y']+k['height']*.55,steps=8)
                    page.mouse.up()
                    assert swipe.get_by_role('status').inner_text()=='Confirmed'
                    swipe.get_by_role('button',name='Undo').click()
                    assert swipe.get_by_role('status').inner_text()=='Pending'
                    swipe.get_by_role('button',name='Confirm',exact=True).press('Space')
                    assert swipe.get_by_role('status').inner_text()=='Confirmed'
                    flip=page.locator('tessera-two-sided-tile')
                    flip.get_by_role('button').press('Space')
                    assert flip.get_by_role('status').inner_text()=='Reverse side'
                    assert flip.get_by_role('button').get_attribute('aria-pressed')=='true'
                    flip.get_by_role('button').click()
                    assert flip.get_by_role('status').inner_text()=='Front side'
                    drawer=page.locator('tessera-pull-drawer')
                    grip=drawer.locator('.drawer')
                    assert grip.get_attribute('draggable')=='false'
                    grip.scroll_into_view_if_needed()
                    b=grip.bounding_box();s=drawer.locator('.stage').bounding_box()
                    page.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2)
                    page.mouse.down()
                    page.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2+s['height']*.29,steps=8)
                    page.mouse.up()
                    assert drawer.get_by_role('status').inner_text()=='Drawer open'
                    page.wait_for_function("()=>{const r=document.querySelector('tessera-pull-drawer').shadowRoot,e=r.querySelector('.drawer'),s=r.querySelector('.stage');return Math.abs(new DOMMatrix(getComputedStyle(e).transform).m42-s.clientHeight*.29)<1}")
                    grip.scroll_into_view_if_needed()
                    b=grip.bounding_box()
                    page.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2)
                    page.mouse.down()
                    page.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2-s['height']*.29,steps=8)
                    page.mouse.up()
                    assert drawer.get_by_role('status').inner_text()=='Drawer closed'
                    drawer.get_by_role('button',name='Open drawer').click()
                    assert drawer.get_by_role('status').inner_text()=='Drawer open'
                if len(catalog)>=162:
                    textproof=page.locator('tessera-text-alignment')
                    textproof.get_by_role('textbox',name='Sample text').fill('Independent ceramic alignment')
                    textproof.get_by_role('button',name='Right').click()
                    assert textproof.locator('.proof').evaluate("(e)=>getComputedStyle(e).textAlign")=='right'
                    textproof.get_by_role('button',name='Justify').click()
                    assert textproof.locator('.proof').evaluate("(e)=>getComputedStyle(e).textAlign")=='justify'
                    ell=page.locator('tessera-ellipsis-toggle')
                    assert ell.locator('.proof').evaluate("(e)=>getComputedStyle(e).textOverflow")=='ellipsis'
                    assert ell.locator('.proof').evaluate("(e)=>e.scrollWidth>e.clientWidth")
                    ell.get_by_role('button',name='Show full text').click()
                    assert ell.locator('.proof').evaluate("(e)=>getComputedStyle(e).whiteSpace")=='normal'
                    ell.get_by_role('button',name='Truncate text').click()
                    assert ell.locator('.proof').evaluate("(e)=>getComputedStyle(e).whiteSpace")=='nowrap'
                    alignment=page.locator('tessera-tile-alignment')
                    alignment.get_by_role('button',name='End').click()
                    assert alignment.locator('.track').evaluate("(e)=>getComputedStyle(e).justifyContent")=='flex-end'
                    alignment.get_by_role('button',name='Center').click()
                    assert alignment.locator('.track').evaluate("(e)=>getComputedStyle(e).justifyContent")=='center'
                    alignment.get_by_role('button',name='Start').click()
                    assert alignment.get_by_role('status').inner_text()=='Start aligned'
                if len(catalog)>=165:
                    sort=page.locator('tessera-dual-sort')
                    assert sort.get_by_role('status').inner_text()=='Fern → Iris → Shell'
                    sort.get_by_role('combobox',name='Primary sort').select_option('price')
                    sort.get_by_role('combobox',name='Secondary sort').select_option('name')
                    assert sort.get_by_role('status').inner_text()=='Fern → Shell → Iris'
                    sort.get_by_role('combobox',name='Direction').select_option('desc')
                    assert sort.get_by_role('status').inner_text()=='Iris → Shell → Fern'
                    match=page.locator('tessera-matching-fields')
                    match.get_by_role('textbox',name='Repeat code').fill('glaze-31')
                    assert match.get_by_role('status').inner_text()=='Codes differ'
                    match.get_by_role('textbox',name='Repeat code').fill('GLAZE-31')
                    assert match.get_by_role('status').inner_text()=='Exact match'
                    match.get_by_role('button',name='Clear both').click()
                    assert match.get_by_role('status').inner_text()=='Enter both codes'
                    status=page.locator('tessera-live-status')
                    status.get_by_role('button',name='Working').click()
                    assert status.get_by_role('status').inner_text()=='Work in progress'
                    status.get_by_role('button',name='Complete').click()
                    assert status.get_by_role('status').inner_text()=='Work complete'
                    status.get_by_role('button',name='Error').click()
                    assert status.get_by_role('status').inner_text()=='Local error state'
                    assert status.get_by_role('status').get_attribute('aria-live')=='polite'
                if len(catalog)>=168:
                    draft=page.locator('tessera-draft-guard')
                    draft.get_by_role('textbox',name='Record note').fill('Iris saved detail')
                    draft.get_by_role('button',name='Switch record').click()
                    assert draft.get_by_role('dialog',name='Unsaved draft').is_visible()
                    draft.get_by_role('button',name='Cancel',exact=True).click()
                    assert draft.get_by_role('textbox',name='Record note').input_value()=='Iris saved detail'
                    assert draft.get_by_role('status').inner_text()=='Record A · Unsaved changes'
                    draft.get_by_role('button',name='Switch record').click()
                    draft.get_by_role('button',name='Save and switch').click()
                    assert draft.get_by_role('status').inner_text()=='Record B · Saved'
                    draft.get_by_role('textbox',name='Record note').fill('Discard me')
                    draft.get_by_role('button',name='Switch record').click()
                    draft.get_by_role('button',name='Discard and switch').click()
                    assert draft.get_by_role('textbox',name='Record note').input_value()=='Iris saved detail'
                    draft.get_by_role('button',name='Switch record').click()
                    assert draft.get_by_role('textbox',name='Record note').input_value()=='Fern clay notes'
                    pref=page.locator('tessera-persistent-preference')
                    pref.get_by_role('combobox',name='Palette').select_option('Coral')
                    pref.get_by_role('checkbox',name='Show guides').uncheck()
                    pref.get_by_role('button',name='Save preference').click()
                    assert pref.get_by_role('status').inner_text()=='Preference saved'
                    pref.get_by_role('combobox',name='Palette').select_option('Ivory')
                    pref.get_by_role('checkbox',name='Show guides').check()
                    pref.get_by_role('button',name='Restore preference').click()
                    assert pref.get_by_role('combobox',name='Palette').input_value()=='Coral'
                    assert not pref.get_by_role('checkbox',name='Show guides').is_checked()
                    pref.get_by_role('button',name='Clear preference').click()
                    pref.get_by_role('button',name='Restore preference').click()
                    assert pref.get_by_role('status').inner_text()=='No saved preference'
                    scope=page.locator('tessera-reset-scope')
                    scope.get_by_role('slider',name='Group A').press('End')
                    scope.get_by_role('slider',name='Group B').press('Home')
                    scope.get_by_role('button',name='Reset A',exact=True).click()
                    assert scope.get_by_role('status').inner_text()=='A 25 · B 0'
                    scope.get_by_role('slider',name='Group A').press('Home')
                    scope.get_by_role('button',name='Reset B',exact=True).click()
                    assert scope.get_by_role('status').inner_text()=='A 0 · B 75'
                    scope.get_by_role('button',name='Reset all',exact=True).click()
                    assert scope.get_by_role('status').inner_text()=='A 25 · B 75'
                if len(catalog)>=169:
                    review=page.locator('tessera-review-seal')
                    review.get_by_role('textbox',name='Tile title').fill('Amber Fern')
                    review.get_by_role('combobox',name='Finish').select_option('Satin')
                    review.get_by_role('button',name='Confirm review').click()
                    assert review.get_by_role('status').inner_text()=='Confirmed: Amber Fern · Satin'
                    assert not review.get_by_role('button',name='Confirm review').is_enabled()
                    review.get_by_role('textbox',name='Tile title').fill('Coral Shell')
                    assert review.get_by_role('status').inner_text()=='Ready for review'
                    assert not review.get_by_role('button',name='Undo confirmation').is_enabled()
                    review.get_by_role('button',name='Confirm review').click()
                    assert review.get_by_role('status').inner_text()=='Confirmed: Coral Shell · Satin'
                    review.get_by_role('button',name='Undo confirmation').click()
                    assert review.get_by_role('status').inner_text()=='Ready for review'
                    review.get_by_role('textbox',name='Tile title').fill(' ')
                    assert not review.get_by_role('button',name='Confirm review').is_enabled()
                page.get_by_role('searchbox',name='Search controls').fill('Glaze Stepper');assert page.locator('.control-card:visible').count()==1
                page.get_by_role('button',name='Reset filters').click();assert page.locator('.control-card:visible').count()==len(catalog)
                print(f'PASS {w}px/{motion}: {len(catalog)} decoded controls, reversible state, keyboard, gallery filters, no overflow')
                ctx.close()
        browser.close()
finally:server.shutdown()
