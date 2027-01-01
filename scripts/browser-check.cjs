const {chromium}=require('playwright-core'),fs=require('fs'),assert=require('node:assert')
;(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROMIUM})
try{
const page=await browser.newPage()
page.setDefaultTimeout(6000)
page.on('pageerror',e=>{console.error(e);process.exitCode=1})
const base='file://'+process.cwd()+'/site/pilot/'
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
 if(process.argv[3]){
  const snapshot=()=>Array.from(document.querySelectorAll('#text h1,#text h2,.prose,figcaption,figure img,.meta,.contents a'),node=>[
   node.tagName,node.id,node.textContent.replace(' ↗',''),node.alt,node.src?.split('/').pop(),getComputedStyle(node).font
  ])
  const expected=await page.evaluate(snapshot)
  const root=require('node:path').resolve(process.argv[3])
  await page.goto(require('node:url').pathToFileURL(root+'/'+slug+'/index.html').href+'#'+hash)
  assert.deepStrictEqual(await page.evaluate(snapshot),expected,slug)
  assert.equal(await page.locator('header a').count(),1)
  assert.equal(await page.locator('header time').count(),0)
  assert.equal(await page.locator('h1 + .details time').count(),2)
  assert.equal(await page.locator('.details a').count(),await page.evaluate(()=>Number(!!recording.source)))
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
 console.log('PASS',slug)
}
}finally{await browser.close()}
})()
