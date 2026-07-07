p = "index.html"
with open(p, "r", encoding="utf-8") as f:
    s = f.read()

old = """function showHome(){
  document.body.classList.add('home-mode');
  let logo=document.getElementById('homeLogo');
  if(logo && state.headerData){
    if(logo.getAttribute('src')!==state.headerData){
      logo.onload=function(){logo.style.display='block';};
      logo.onerror=function(){logo.style.display='none';};
      logo.setAttribute('src',state.headerData);
    }
    logo.style.display='block';
  }
  let ft=document.getElementById('formTitle');
  if(ft) ft.textContent="Formulaire d'examen";
}"""

new = """function showHome(){
  document.body.classList.add('home-mode');
  let logo=document.getElementById('homeLogo');
  if(logo && state.headerData){
    // Always ensure visibility
    logo.style.display='block';
    // Set src only if empty (to handle initial load and changes)
    if(!logo.getAttribute('src')){
      logo.onload=function(){logo.style.display='block';};
      logo.onerror=function(){logo.style.display='none';};
      logo.setAttribute('src',state.headerData);
    }
  } else if(logo){
    logo.style.display='none';
  }
  let ft=document.getElementById('formTitle');
  if(ft) ft.textContent="Formulaire d'examen";
}"""

s = s.replace(old, new, 1)

with open(p, "w", encoding="utf-8") as f:
    f.write(s)
print("showHome fixed - logo always visible after first src set")
