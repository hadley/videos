// Keep existing #section-N reader links valid across both views.
function addContents(root, after) {
  const headings = root.querySelectorAll(':scope > h2')
  if (!headings.length) return
  const contents = document.createElement('div')
  contents.className = 'contents'
  const label = document.createElement('strong')
  label.textContent = 'Contents'
  const nav = document.createElement('nav')
  nav.setAttribute('aria-label','Table of contents')
  for (const heading of headings) {
    const title = heading.textContent
    const href = '#' + heading.id
    const link = document.createElement('a')
    link.href = href
    link.textContent = title
    const time = document.createElement('span')
    const source = heading.nextElementSibling?.querySelector('.meta a, .meta span:first-child, small a')
    time.textContent = source?.textContent.replace(' ↗','') || ''
    link.append(time)
    nav.append(link)

    const anchor = document.createElement('a')
    anchor.href = href
    anchor.className = 'permalink'
    anchor.textContent = '#'
    anchor.title = 'Link to this section'
    anchor.setAttribute('aria-label','Link to ' + title)
    heading.append(anchor)
  }
  contents.append(label, nav)
  after.after(contents)
}
