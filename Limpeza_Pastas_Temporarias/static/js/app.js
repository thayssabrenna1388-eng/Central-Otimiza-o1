const toggle=document.getElementById("themeToggle");
if(toggle){
  const root=document.documentElement;
  const setTheme=(light)=>{
    if(light)root.dataset.theme="light";
    else delete root.dataset.theme;
    toggle.textContent=light?"☾ Tema":"◐ Tema";
    toggle.setAttribute("aria-pressed",String(light));
  };
  setTheme(root.dataset.theme==="light");
  toggle.addEventListener("click",()=>{
    const light=root.dataset.theme!=="light";
    setTheme(light);
    localStorage.setItem("tempclean-theme",light?"light":"dark");
  });
}
const all=document.getElementById("selectAll");
const boxes=[...document.querySelectorAll('input[name="arquivos"]')];
const count=document.getElementById("selectedCount");
function updateCount(){if(count)count.textContent=boxes.filter(b=>b.checked).length+" selecionados";}
if(all){all.addEventListener("change",()=>{boxes.forEach(b=>b.checked=all.checked);updateCount();});}
boxes.forEach(b=>b.addEventListener("change",()=>{if(all)all.checked=boxes.length>0&&boxes.every(x=>x.checked);updateCount();}));
