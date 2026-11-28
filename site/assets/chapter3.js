"use strict";
(()=>{
 const root=document.getElementById("chapter3-checklist");if(!root)return;
 const list=[...root.querySelectorAll('input[type="checkbox"][data-mission]')];
 const progress=root.querySelector("#chapter3-progress");
 const bar=root.querySelector("#chapter3-progressbar");
 const fill=root.querySelector("#chapter3-fill");
 const reset=root.querySelector("#chapter3-reset");
 const copy=root.querySelector("#chapter3-copy");
 const feedback=root.querySelector("#chapter3-feedback");
 const storageKey="gtasix_chapter3_missions_v1";
 let available=true;
 try{
   const saved=JSON.parse(localStorage.getItem(storageKey)||"[]");
   if(Array.isArray(saved)){list.forEach((box,i)=>box.checked=saved.includes(i));}
 }catch{available=false;}
 const safeSave=()=>{
  if(!available)return;
  try{localStorage.setItem(storageKey,JSON.stringify(list.flatMap((box,i)=>box.checked?[i]:[])));}catch{available=false;}
 };
 const update=()=>{
  const finished=list.filter(box=>box.checked).length;
  progress.textContent=finished+" of "+list.length+" completed";
  bar.setAttribute("aria-valuemax",String(list.length));
  bar.setAttribute("aria-valuenow",String(finished));
  fill.style.width=(finished/list.length*100)+"%";
  safeSave();
 };
 list.forEach(box=>box.addEventListener("change",update));
 reset.addEventListener("click",()=>{
  if(!list.some(box=>box.checked)){feedback.textContent="Your checklist is already clear.";return;}
  if(!confirm("Clear your saved Chapter 3 checklist?"))return;
  list.forEach(box=>box.checked=false);update();
  feedback.textContent="Checklist cleared.";
 });
 copy.addEventListener("click",async()=>{
  const remaining=list.filter(x=>!x.checked).map(x=>x.closest("li")?.innerText.trim()).filter(Boolean);
  const value=remaining.length?"GTA VI Chapter 3 missions remaining:\n"+remaining.map((x,i)=>(i+1)+". "+x).join("\n"):"All "+list.length+" Chapter 3 missions checked.";
  try{await navigator.clipboard.writeText(value);feedback.textContent="Remaining missions copied.";}
  catch{
   const box=document.createElement("textarea");box.value=value;box.readOnly=true;box.style.cssText="width:100%;min-height:120px;margin-top:10px;padding:10px";
   feedback.replaceChildren(document.createTextNode("Select and copy your remaining missions: "),box);
   box.focus();box.select();
  }
 });
 update();
})();