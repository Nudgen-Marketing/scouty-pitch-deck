const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');

(async () => {
  const browser = await chromium.launch({headless:true, ...(process.env.CHROME_PATH ? {executablePath:process.env.CHROME_PATH} : {})});
  try {
    for (const file of ['scouty-pitch-deck.html','scouty-pitch-deck-vi.html','scouty-pitch-deck-zh-Hant.html','scouty-pitch-deck-ja.html']) {
      const page = await browser.newPage({viewport:{width:1440,height:900}});
      await page.goto(pathToFileURL(path.resolve(__dirname,'..',file)).href);
      const active = () => page.locator('.slide.active').getAttribute('id');
      const wheel = (deltaY, options={}) => page.evaluate(({deltaY,options}) => {
        const {selector='.slide.active', ...init} = options;
        document.querySelector(selector).dispatchEvent(new WheelEvent('wheel',{deltaY,bubbles:true,cancelable:true,...init}));
      }, {deltaY,options});
      await page.mouse.move(700,400);
      await page.mouse.wheel(0,100);
      await page.waitForTimeout(50);
      assert.equal(await active(),'slide-2',`${file}: real mouse wheel`);
      await page.goto(pathToFileURL(path.resolve(__dirname,'..',file)).href+'#slide-1');
      await page.reload();
      await page.evaluate(() => {
        for (let i=0;i<8;i++) document.querySelector('.slide.active').dispatchEvent(new WheelEvent('wheel',{deltaY:80,bubbles:true,cancelable:true}));
      });
      assert.equal(await active(),'slide-2',`${file}: momentum advances once`);
      await wheel(-100);
      assert.equal(await active(),'slide-1',`${file}: reverse direction immediately`);
      await wheel(-100);
      assert.equal(await active(),'slide-1',`${file}: first boundary`);
      await wheel(100);
      assert.equal(await active(),'slide-2',`${file}: reverse from boundary`);
      await page.waitForTimeout(250);
      await wheel(100,{ctrlKey:true});
      await wheel(100,{metaKey:true});
      await wheel(10,{deltaX:100});
      assert.equal(await active(),'slide-2',`${file}: zoom and horizontal scroll`);
      await page.keyboard.press('End');
      await wheel(100);
      const last = await active();
      await wheel(-100,{selector:'.slide.active a'});
      assert.notEqual(await active(),last,`${file}: scroll over linked panel`);
      await page.waitForTimeout(250);
      await wheel(1,{deltaMode:2});
      assert.equal(await active(),last,`${file}: page delta units`);
      await wheel(100);
      assert.equal(await active(),last,`${file}: last boundary`);
      await page.evaluate(() => {
        const box=document.createElement('div');box.id='wheel-reader';
        box.style.cssText='height:50px;overflow-y:auto';
        box.innerHTML='<div style="height:200px">Scrollable content</div>';
        document.querySelector('.slide.active').append(box);box.scrollTop=50;
      });
      await page.waitForTimeout(250);
      await wheel(-100,{selector:'#wheel-reader'});
      assert.equal(await active(),last,`${file}: inner scrolling`);
      await page.locator('#wheel-reader').evaluate(el=>{el.scrollTop=0;});
      await wheel(-100,{selector:'#wheel-reader'});
      assert.equal(await active(),last,`${file}: inner scroll momentum stays on slide`);
      await page.waitForTimeout(250);
      await wheel(-4,{deltaMode:1});
      assert.notEqual(await active(),last,`${file}: line delta units`);
      await page.close();
      console.log(`PASS ${file}: wheel directions, links, momentum, boundaries, zoom, delta units and inner scrolling`);
    }
  } finally { await browser.close(); }
})().catch(error=>{console.error(error);process.exit(1);});
