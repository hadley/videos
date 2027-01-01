const {chromium}=require('playwright-core'),fs=require('fs'),assert=require('node:assert')
;(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROMIUM})
try{
const page=await browser.newPage()
page.setDefaultTimeout(6000)
page.on('pageerror',e=>{console.error(e);process.exitCode=1})
const base='file://'+process.cwd()+'/site/pilot/'
const site=process.argv[3] && require('node:url').pathToFileURL(require('node:path').resolve(process.argv[3])+'/')
let entries
if(site){
 await page.goto(new URL('index.html',site).href)
 entries=await page.locator('.catalog li').evaluateAll(items=>items.map(item=>({
  url:item.querySelector('.title').href,
  badge:item.querySelector('.badge').href,
  format:item.querySelector('.badge').textContent,
  image:item.querySelector('img')?.src,
 })))
 for(const width of [375,920,1280]){
  await page.setViewportSize({width,height:800})
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth &&
   [...document.querySelectorAll('.entry')].every(item=>{
    const title=item.querySelector('.title').getBoundingClientRect()
    const times=item.querySelector('.times').getBoundingClientRect()
    return times.left>=0 && (innerWidth<920 ? times.bottom<=title.top : times.right<title.left)
   })))
 }
}
for(const slug of fs.readFileSync(process.argv[2]||'scripts/regression.txt','utf8').trim().split('\n')){
 const hash=slug==='2016-managing-many-models-with-r'?'section-118':'read'
 await page.goto(base+'index.html?talk='+slug+'#'+hash)
 await page.waitForSelector('article')
 if(hash==='section-118'){
  await page.reload()
  await page.waitForSelector('#section-118')
  assert.equal(await page.textContent('#section-118'),'Q&A#')
 }
 for(const width of [375,1280]){
  await page.setViewportSize({width,height:800})
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 }
 const actual=await page.evaluate(()=>markdown())
 assert(actual===fs.readFileSync('site/pilot/'+slug+'/decisions.md','utf8'))
 const entry=site && entries.find(e=>e.url===new URL(slug+'/',site).href)
 if(site){
  const snapshot=()=>Array.from(document.querySelectorAll('#text h1,#text h2,.prose,figcaption,figure img,.meta,.contents a'),node=>[
   node.tagName,node.id,(node.matches('h1')?node.firstChild.textContent.trimEnd():node.textContent).replace(' ↗',''),node.alt,node.src?.split('/').pop(),getComputedStyle(node).font
  ])
  const expected=await page.evaluate(snapshot)
  assert(entry,slug)
  await page.goto(entry.url+'index.html#'+hash)
  assert.deepStrictEqual(await page.evaluate(snapshot),expected,slug)
  assert.equal(await page.locator('.home').getAttribute('href'),'../')
  assert.equal(await page.locator('header').count(),0)
  assert.equal(await page.locator('.talk-title + .details time').count(),2)
  assert.equal(await page.locator('.details .original').count(),await page.evaluate(()=>Number(!!recording.source)))
  assert.equal(await page.locator('.details .badge').evaluate(a=>a.href),entry.badge)
  assert.equal(await page.evaluate(()=>document.querySelector('figure img')?.src),entry.image)
  assert.equal(await page.locator('textarea,aside,input,#mode').count(),0)
  for(const width of [375,1280]){
   await page.setViewportSize({width,height:800})
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  }
 }else await page.goto(base+slug+'/decisions.html')
 assert(await page.evaluate(async()=>{
  const imgs=Array.from(document.images).filter(i=>i.closest('figure'))
  for(const img of imgs){const probe=new Image();probe.src=img.src;await probe.decode()}
  return imgs.every(i=>i.alt&&(i.closest('figure').querySelector('figcaption')?.textContent.trim() || i.closest('figure').getBoundingClientRect().width<=341)) &&
    Array.from(document.querySelectorAll('a[href^="#"]')).every(a=>document.getElementById(a.hash.slice(1)))
 }))
 if(await page.locator('figure img').count()){
  await page.locator('figure img').first().click()
  await page.waitForSelector('#zoom[open]')
  await page.click('[aria-label="Zoom in"]')
  await page.click('#zoom-close')
 }
 if(site){
  const badge=new URL(entry.badge)
  badge.pathname+='index.html' // Directory URLs need an explicit filename under file://.
  await page.goto(badge.href)
  const format=entries.filter(e=>e.format===entry.format)
  assert.equal(entry.badge,new URL(entry.format.toLowerCase()+'s/',site).href)
  const visible=await page.locator('.title:visible').evaluateAll(links=>links.map(a=>a.href))
  assert.deepStrictEqual(visible,format.map(e=>e.url),slug)
  assert.equal(await page.locator('.show-all, a.badge').count(),0)
  assert.equal(await page.locator('span.badge').count(),format.length)
 }
 console.log('PASS',slug)
}
}finally{await browser.close()}
})()
