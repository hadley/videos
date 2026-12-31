(() => {
  const dialog = document.createElement('dialog')
  dialog.id = 'zoom'
  dialog.setAttribute('aria-label','Screenshot viewer')
  dialog.innerHTML = `
    <div id="zoom-stage"><img draggable="false"></div>
    <div><div id="zoom-caption"></div>
      <div id="zoom-bar">
        <button aria-label="Zoom out">−</button>
        <button id="zoom-fit" aria-label="Fit to screen" title="Fit to screen"></button>
        <button aria-label="Zoom in">+</button>
        <button id="zoom-close" aria-label="Close viewer" autofocus>×</button>
      </div>
    </div>`
  document.body.append(dialog)
  const stage = dialog.firstElementChild
  const image = stage.firstElementChild
  const [minus,fit,plus,close] = dialog.querySelectorAll('button')
  const pointers = new Map()
  let scale=1, x=0, y=0, moved=false, start
  function draw(){
    if(!dialog.open || !image.naturalWidth)return
    const w=stage.clientWidth, h=stage.clientHeight
    const ratio=Math.min(w/image.naturalWidth,h/image.naturalHeight)
    const width=image.naturalWidth*ratio, height=image.naturalHeight*ratio
    const clamp=(v,limit)=>Math.sign(v)*Math.min(Math.abs(v),Math.max(0,limit/2))
    x=clamp(x,width*scale-w)
    y=clamp(y,height*scale-h)
    image.style.width=width+'px'
    image.style.transform=`translate(${x-width*scale/2}px,${y-height*scale/2}px) scale(${scale})`
    stage.style.cursor=scale===1?'zoom-in':'grab'
    fit.textContent=Math.round(scale*100)+'%'
    minus.disabled=scale===1
    plus.disabled=scale===8
  }
  function zoom(value,cx=0,cy=0){
    const next=Math.max(1,Math.min(8,value))
    x=cx+(x-cx)*next/scale
    y=cy+(y-cy)*next/scale
    scale=next
    draw()
  }
  function open(img){
    image.alt=img.alt
    image.src=img.src
    dialog.querySelector('#zoom-caption').textContent=img.closest('figure')?.querySelector('figcaption')?.textContent || ''
    x=y=0
    scale=1
    dialog.showModal()
    draw()
  }
  document.addEventListener('click',e=>{
    const a=e.target.closest('figure>a,#full')
    if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return
    e.preventDefault()
    open(a.querySelector('img'))
  })
  image.onload=draw
  new ResizeObserver(draw).observe(stage)
  minus.onclick=()=>zoom(scale/1.5)
  plus.onclick=()=>zoom(scale*1.5)
  fit.onclick=()=>zoom(1)
  close.onclick=()=>dialog.close()
  dialog.onclose=()=>pointers.clear()
  dialog.onkeydown=e=>{
    e.stopPropagation()
    if(e.key==='+'||e.key==='=')plus.click()
    if(e.key==='-')minus.click()
    if(e.key==='0')fit.click()
  }
  function point(e){
    const r=stage.getBoundingClientRect()
    return {x:e.clientX-r.left-r.width/2,y:e.clientY-r.top-r.height/2}
  }
  stage.onwheel=e=>{
    e.preventDefault()
    const p=point(e)
    zoom(scale*Math.exp(-e.deltaY*.003),p.x,p.y)
  }
  stage.onpointerdown=e=>{
    stage.setPointerCapture(e.pointerId)
    start=point(e)
    pointers.set(e.pointerId,start)
    moved=pointers.size>1
  }
  stage.onpointermove=e=>{
    const old=pointers.get(e.pointerId)
    if(!old)return
    const p=point(e)
    const other=[...pointers.values()].find(q=>q!==old)
    if(other){
      const distance=q=>Math.hypot(q.x-other.x,q.y-other.y)
      zoom(scale*distance(p)/Math.max(1,distance(old)),other.x,other.y)
    }else{
      if(Math.hypot(p.x-start.x,p.y-start.y)>5)moved=true
      x+=p.x-old.x
      y+=p.y-old.y
      draw()
    }
    pointers.set(e.pointerId,p)
  }
  stage.onpointercancel=e=>pointers.delete(e.pointerId)
  stage.onpointerup=e=>{
    pointers.delete(e.pointerId)
    if(moved)return
    const p=point(e), r=image.getBoundingClientRect()
    if(e.clientY<r.top||e.clientY>r.bottom||e.clientX<r.left||e.clientX>r.right)dialog.close()
    else zoom(scale===1?2.5:1,p.x,p.y)
  }
  window.zoomScreenshot=open
})()
