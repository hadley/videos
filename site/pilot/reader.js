function element(tag,parent,text){
 const node=document.createElement(tag)
 parent.append(node)
 if(text!==undefined)node.textContent=text
 return node
}
function stamp(seconds){
 return Math.floor(seconds/60)+':'+String(Math.floor(seconds%60)).padStart(2,'0')
}
function publicLink(source,seconds){
 if(!source||!/(youtube\.com|vimeo\.com)/.test(source))return null
 const t=Math.floor(seconds)
 return source.includes('youtube.com')?source+'&t='+t+'s':source+'#t='+t+'s'
}
function renderParagraph(text,p,link,notes){
 const article=element('article',text)
 article.id='p'+p.number
 const meta=element('div',article)
 meta.className='row meta'
 const url=link(p.start)
 const time=element(url?'a':'span',meta,stamp(p.start)+(url?' ↗':''))
 if(url){
  time.href=url
  time.target='_blank'
 }
 const prose=element('div',article)
 prose.className='prose'
 p.text.split('\\\n').forEach(turn=>{
  const label=turn.match(/^\*\*([^*\n]+):\*\* /)
  if(label)element('strong',prose,label[1]).className='speaker'
  turn.slice(label?label[0].length:0).split('`').forEach((part,j)=>j%2?element('code',prose,part):prose.append(part))
 })
 if(notes)notes(article,meta,p)
 return element('div',article)
}

function renderTranscript(text,talk,shots,link,imageBase,editor){
 for(const p of talk.paras){
  if(p.heading)element('h2',text,p.heading).id=(editor?'review-section-':'section-')+p.number
  const parent=renderParagraph(text,p,link,editor?.paragraphNotes)
  parent.className='images'
  if(editor){
   editor.renderImages(p.number)
   continue
  }
  for(const s of shots){
   if(!s.keep||s.paragraph!==p.number)continue
   const figure=element('figure',parent)
   const anchor=element('a',figure)
   anchor.href=imageBase+s.image
   anchor.target='_blank'
   const target=element('div',anchor)
   if(talk.slug==='2016-managing-many-models-with-r'&&s.time>=30&&s.time<2800)target.className=s.time===1931?'screen table':'screen'
   const img=element('img',target)
   img.loading='lazy'
   img.src=anchor.href
   img.alt=s.alt||'Frame at '+stamp(s.time)
   if(talk.compact){
    figure.className='portrait'
    const article=parent.parentElement
    article.classList.add('conversation')
    article.querySelector('.prose').before(parent)
   }
   else if(s.caption)element('figcaption',figure,s.caption)
  }
 }
 addContents(text,text.querySelector('.details') || text.querySelector('h1'))
}
