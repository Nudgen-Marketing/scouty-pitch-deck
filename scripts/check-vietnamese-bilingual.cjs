/* Browser acceptance for the standalone Vietnamese / English edition. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs');
const {pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'..');
const url=pathToFileURL(path.join(root,'scouty-pitch-deck-vi.html')).href;
const sizes=[[1920,1080],[1440,900],[1280,720],[768,1024],[390,844],[375,667]];
(async()=>{
 const browser=await chromium.launch({headless:true,...(process.env.CHROME_PATH?{executablePath:process.env.CHROME_PATH}:{})});
 try {
 const page=await browser.newPage();
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto(url+'#slide-4');
 assert.equal(await page.locator('html').getAttribute('lang'),'vi');
 await page.locator('#language-toggle').focus();
 await page.keyboard.press('Space');
 assert.equal(await page.locator('html').getAttribute('lang'),'en');
 assert.equal(await page.locator('.slide.active').getAttribute('id'),'slide-4');
 assert.equal(await page.locator('#prev').getAttribute('aria-label'),'Previous slide');
 await page.keyboard.press('ArrowRight');
 assert.equal(await page.locator('.counter').textContent(),'5 / 10');
 await page.keyboard.press('ArrowLeft');
 assert.equal(await page.locator('.counter').textContent(),'4 / 10');
 await page.keyboard.press('Enter');
 assert.equal(await page.locator('html').getAttribute('lang'),'vi');
 await page.locator('#language-toggle').click();
 assert.equal(await page.locator('#title-1').textContent(),'Find the right buyers.Start a conversation.');
 assert.equal(await page.locator('.cta').innerText(),'Try Scouty ↗');
 assert.equal(await page.locator('[data-en]').count(),94);
 await page.reload();
 assert.equal(await page.locator('html').getAttribute('lang'),'vi');
 for(const lang of ['vi','en']) {
  for(const [width,height] of sizes){
   await page.setViewportSize({width,height});
   await page.goto(url);
   await page.emulateMedia({reducedMotion:'reduce'});
   if(lang==='en')await page.locator('#language-toggle').click();
   for(let i=1;i<=10;i++){
    await page.evaluate(n=>{location.hash='slide-'+n},i);
    await page.waitForTimeout(60);
    assert.equal(await page.locator('.slide:visible').count(),1);
    const clipped=await page.locator('.slide.active').evaluate(s=>Array.from(s.querySelectorAll('.inner *')).filter(e=>{
     const r=e.getBoundingClientRect();return r.width&&r.height&&(r.left<0||r.right>innerWidth+1||r.top<0||r.bottom>innerHeight-49);
    }).map(e=>e.tagName+'.'+e.className));
    assert.deepEqual(clipped,[],`${lang} slide ${i} ${width}x${height}`);
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&document.documentElement.scrollHeight<=innerHeight));
    const small=await page.locator('.slide.active').evaluate(s=>Array.from(s.querySelectorAll('*')).filter(e=>Array.from(e.childNodes).some(n=>n.nodeType===3&&n.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<18).map(e=>e.tagName));
    assert.deepEqual(small,[]);
   }
  }
  // Navigation remains available while the language control has keyboard focus.
  await page.keyboard.press('Home');
  assert(await page.locator('#prev').isDisabled());
  await page.keyboard.press('ArrowRight');
  assert.equal(await page.locator('.counter').textContent(),'2 / 10');
  await page.keyboard.press('End');
  assert(await page.locator('#next').isDisabled());
  await page.locator('#prev').click();
  assert.equal(await page.locator('.counter').textContent(),'9 / 10');
  await page.evaluate(()=>{
   document.dispatchEvent(new TouchEvent('touchstart',{touches:[new Touch({identifier:1,target:document.body,clientX:300,clientY:180})]}));
   document.dispatchEvent(new TouchEvent('touchend',{changedTouches:[new Touch({identifier:1,target:document.body,clientX:80,clientY:190})]}));
  });
  assert.equal(await page.locator('.counter').textContent(),'10 / 10');
  await page.setViewportSize({width:1440,height:900});
  await page.keyboard.press('Home');
  fs.mkdirSync(path.join(root,'output'),{recursive:true});
  await page.screenshot({path:path.join(root,`output/scouty-vi-bilingual-${lang}.png`)});
  await page.emulateMedia({media:'print'});
  assert.equal(await page.locator('#language-toggle').isVisible(),false);
  const printOverflow=await page.locator('.slide').evaluateAll(slides=>slides.flatMap(s=>{
   const outer=s.getBoundingClientRect();
   return Array.from(s.querySelectorAll('.inner *')).filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&(r.bottom>outer.bottom+1||r.right>outer.right+1||r.top<outer.top);}).map(e=>s.id+':'+e.tagName);
  }));
  assert.deepEqual(printOverflow,[],'Print content must fit each page');
  const pdf=await page.pdf({path:path.join(root,`output/scouty-vi-bilingual-${lang}.pdf`),preferCSSPageSize:true,printBackground:true});
  assert.equal((pdf.toString('latin1').match(/\/Type\s*\/Page\b/g)||[] ).length,10,'Ten printed pages');
  await page.emulateMedia({media:'screen'});
  assert.deepEqual(errors,[]);
  console.log(`PASS: ${lang}, ten slides, six viewports, navigation and ten-page PDF`);
 }
 } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exit(1)});
