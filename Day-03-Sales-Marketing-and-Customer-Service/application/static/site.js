document.querySelectorAll("[data-filter]").forEach(input=>{
 const card=input.closest(".panel"), rows=[...card.querySelectorAll("tbody tr")];
 input.addEventListener("input",()=>{
  let n=0;
  for(const row of rows){row.hidden=!row.textContent.toLowerCase().includes(input.value.toLowerCase());if(!row.hidden)n++}
  card.querySelector("[data-count]").textContent=n+" records";
 });
});
document.querySelectorAll("[data-preview]").forEach(button=>button.addEventListener("click",()=>{
 const section=button.closest(".simulation"),value=section.querySelector("select").value;
 section.querySelector("[data-message]").textContent=value?"Simulation: "+value+". No records were changed.":"Select an action to preview.";
}));
const lead=document.querySelector("#lead-source");
if(lead)lead.addEventListener("change",()=>{
 if(!lead.value)return;
 ["engagement","visits","fit","days_idle"].forEach((key,index)=>document.querySelector('[name="'+key+'"]').value=lead.value.split(",")[index]);
});
