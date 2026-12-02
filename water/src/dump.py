import asyncio, json, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':800},locale='en-US')
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+sys.argv[1]+'?lang=en'); await pg.wait_for_timeout(500)
        d=await pg.evaluate('window.__dump()'); json.dump(d,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
        print(len(d),'strings; errors:',errs); await b.close()
asyncio.run(main())
