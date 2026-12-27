const {chromium}=require('playwright-core'), assert=require('node:assert'),fs=require('fs');
(async()=>{
const b=await chromium.launch({channel:'chrome',headless:true})
try{
const p=await b.newPage({viewport:{width:1280,height:920},bypassCSP:true})
p.setDefaultTimeout(4000)
await p.addInitScript({path:require.resolve('axe-core/axe.min.js')})
await p.goto('http://127.0.0.1:5055/reviews')
let axe=async()=>assert.deepEqual(await p.evaluate(async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes[0].target])),[])
await axe()
if(process.env.DESK_SCREENSHOT) await p.screenshot({path:process.env.DESK_SCREENSHOT,fullPage:true})
let key=k=>p.keyboard.press(k), run=async()=>{await p.waitForSelector('#decision');assert(await p.locator('#decision:focus').count());return p.locator('.outcome').getAttribute('data-run')}
await p.focus('#choice');await key('Enter');let id=await run();await axe()
await p.focus('#choice');await key('ArrowDown');await key('ArrowDown');await key('ArrowDown')
assert.equal(await p.locator('.outcome').count(),0)
await key('Tab');await key('Space');assert.notEqual(id,await run());assert.match(await p.innerText('#decision'),/Review/);assert.equal(await p.locator('table').count(),0)
let release;const hold=new Promise(r=>release=r)
await p.route('**/preview/card-payments',async route=>{await hold;await route.continue()})
await p.selectOption('#choice','card-payments');await p.click('#run')
await p.selectOption('#choice','online-transfers-domestic');await p.click('#run');await run()
let late=p.waitForResponse(r=>r.url().endsWith('card-payments'));release();await (await late).finished();await p.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))))
assert.match(await p.innerText('#verification'),/Failed/);assert.equal(await p.locator('table').count(),0)
for (const [slug,decision,status,counts] of [
  ['card-payments','Block','Passed',1],
  ['online-transfers-domestic','Block','Failed',0],
  ['wire-transfers','Review','Passed',0],
  ['mobile-wallet-payments','Approve','Passed',1],
  ['merchant-payouts','Review','Passed',1]
]) {
  await p.selectOption('#choice',slug)
  await p.click('#run')
  await run()
  assert.equal(await p.locator('.outcome').getAttribute('data-slug'),slug)
  assert((await p.innerText('#decision')).startsWith(decision+' ·'))
  assert((await p.innerText('#verification')).includes('Simulated verification · '+status))
  assert.match(await p.innerText('#why'),/^Reason · .+/)
  assert.match(await p.innerText('#next-action'),/^Next action · .+/)
  assert.equal(await p.locator('table').count(),counts)
  assert.equal(await p.locator('.bridge.gap').count(),status==='Failed'?1:0)
  await axe()
  if(process.env.WEEK7_EVIDENCE)
    await p.locator('.outcome').screenshot({path:process.env.WEEK7_EVIDENCE+'/'+slug+'.png'})
}
for(let width of [900,390,320]){
await p.setViewportSize({width,height:800})
assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width)
}
await axe()
await p.route('**/preview/*',route=>route.abort())
await p.click('#run')
await p.waitForSelector('#notice:not(:empty)')
await p.waitForFunction(()=>document.querySelector('#notice').textContent.includes('unavailable'))
assert.equal(await p.locator('.outcome').count(),0)
await p.click('a[href="/"]')
await axe()
assert.equal(await p.locator('.entry').count(),5)
assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),320)
await p.click('.summary .block')
await axe()
assert(await p.locator('.entry').count()>0)
assert.equal(await p.locator('.entry .tag:not(.block)').count(),0)
await p.click('nav a[href="/history"]')
await axe()
await p.locator('.entry').first().click()
await axe()
assert.match(await p.innerText('#decision'),/Review/)
await p.click('nav a[href="/"]')
await p.click('.quick a[href$="wire-transfers"]')
assert.equal(await p.inputValue('#choice'),'wire-transfers')
console.log('keyboard, stale responses, filters and queue navigation passed')
}finally{await b.close()}
})()
