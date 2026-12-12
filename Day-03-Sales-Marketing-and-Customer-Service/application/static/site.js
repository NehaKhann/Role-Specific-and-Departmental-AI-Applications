document.querySelectorAll("[data-filter]").forEach(input=>{
 const card=input.closest(".panel"), rows=[...card.querySelectorAll("tbody tr")];
 input.addEventListener("input",()=>{
  let n=0;
  for(const row of rows){row.hidden=!row.textContent.toLowerCase().includes(input.value.toLowerCase());if(!row.hidden)n++}
  card.querySelector("[data-count]").textContent=n+" records";
 });
});
const lead=document.querySelector("#lead-source");
if(lead)lead.addEventListener("change",()=>{
 if(!lead.value)return;
 ["engagement","visits","fit","days_idle"].forEach((key,index)=>document.querySelector('[name="'+key+'"]').value=lead.value.split(",")[index]);
});
for (const search of document.querySelectorAll('[data-record-search]')) {
  search.addEventListener('input', () => {
    const query = search.value.trim().toLowerCase();
    for (const record of search.closest('section').querySelectorAll('.record')) {
      record.hidden = !record.textContent.toLowerCase().includes(query);
    }
  });
}
for (const button of document.querySelectorAll('[data-confirm]')) {
  button.addEventListener('click', (event) => {
    if (!window.confirm('Delete this fictional record? Linked records prevent deletion.')) event.preventDefault();
  });
}

for (const button of document.querySelectorAll('[data-sort]')) {
  button.addEventListener('click', () => {
    const header = button.closest('th');
    const index = header.cellIndex;
    const direction = header.getAttribute('aria-sort') === 'ascending' ? -1 : 1;
    for (const peer of header.parentElement.children) peer.removeAttribute('aria-sort');
    header.setAttribute('aria-sort', direction === 1 ? 'ascending' : 'descending');
    const body = header.closest('table').tBodies[0];
    const collator = new Intl.Collator(undefined, {numeric: true, sensitivity: 'base'});
    const sorted = [...body.rows].sort((a, b) => direction * collator.compare(a.cells[index].textContent, b.cells[index].textContent));
    body.append(...sorted);
  });
}
for (const form of document.querySelectorAll('main form')) {
  form.addEventListener('submit', event => {
    const button = event.submitter;
    if (!button) return;
    if (form.getAttribute('aria-busy') === 'true') {
      event.preventDefault();
      return;
    }
    form.setAttribute('aria-busy', 'true');
    const status = document.createElement('span');
    status.setAttribute('role', 'status');
    status.textContent = form.dataset.pendingMessage || ' Processing…';
    button.after(status);
  });
}
