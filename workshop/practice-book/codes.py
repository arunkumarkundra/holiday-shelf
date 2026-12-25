import asyncio,json; from playwright.async_api import async_playwright
async def main():
    J=json.load(open('book.json'))
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await (await b.new_context(reduced_motion='reduce')).new_page(); await pg.goto('http://localhost:8124/index.html'); await pg.wait_for_timeout(800); await pg.evaluate("document.querySelector('details').open=true"); ok=0
        for q in J['pages']:
            await pg.fill('#code',q['code']); await pg.click('#open'); s=await pg.inner_text('#say'); c=await pg.inner_text('#cmsg'); bits=await pg.evaluate("JSON.parse(localStorage.getItem('kolam2')).on"); ok+= s=='One line' and c=='Opened.' and bits==q['on']
        print('codes that open the same single line:',ok,'of',len(J['pages']))
asyncio.run(main())
