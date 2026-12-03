{
const $=id=>document.getElementById(id);
const yr=$("yr");if(yr)yr.textContent=new Date().getFullYear();

const top=$("top");
const onScroll=()=>top&&top.classList.toggle("sc",scrollY>10);addEventListener("scroll",onScroll,{passive:true});onScroll();

const burger=$("burger"),drawer=$("drawer");
if(burger&&drawer){
  const setMenu=o=>{drawer.classList.toggle("open",o);burger.setAttribute("aria-expanded",o);burger.setAttribute("aria-label",o?"Close menu":"Open menu")};
  burger.addEventListener("click",()=>setMenu(!drawer.classList.contains("open")));
  drawer.addEventListener("click",e=>{if(e.target.closest("a"))setMenu(false)});
  addEventListener("keydown",e=>{if(e.key==="Escape")setMenu(false)});
}

const io="IntersectionObserver" in window?new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}},{rootMargin:"0px 0px -8% 0px"}):null;
document.querySelectorAll(".rv").forEach(el=>{if(io)io.observe(el);else el.classList.add("in")});

const f=$("enq");
if(f){
  const out=$("out"),ok=$("ok"),err=$("f-err"),send=$("f-send");
  const v=id=>$(id).value.trim();
  const EMAIL="TLGsouthsudan@gmail.com",WA="https://wa.me/211981281414";
  let body="";
  f.addEventListener("submit",async e=>{
    e.preventDefault();
    const miss=[];if(!v("f-name"))miss.push("your name");if(!/^\S+@\S+\.\S+$/.test(v("f-email")))miss.push("a valid email");if(!v("f-msg"))miss.push("your requirement");
    if(miss.length){err.textContent="Please add "+miss.join(", ")+".";return}
    err.textContent="";out.classList.remove("on");ok.classList.remove("on");
    if(v("f-hp"))return;
    body=`Service: ${v("f-svc")}\nName: ${v("f-name")}\nOrganisation: ${v("f-org")||"-"}\nEmail: ${v("f-email")}\nPhone: ${v("f-phone")||"-"}\n\nRequirement:\n${v("f-msg")}`;
    const label=send.innerHTML;send.disabled=true;send.textContent="Sending…";
    try{
      const r=await fetch("https://formsubmit.co/ajax/"+EMAIL,{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json"},
        body:JSON.stringify({_subject:"New website enquiry: "+v("f-svc"),_template:"table",_replyto:v("f-email"),_honey:"",
          Name:v("f-name"),Organisation:v("f-org")||"-",Email:v("f-email"),Phone:v("f-phone")||"-",Service:v("f-svc"),Requirement:v("f-msg"),Page:location.pathname})});
      const j=await r.json().catch(()=>({}));
      if(!r.ok||String(j.success)!=="true")throw new Error(j.message||"Failed");
      f.querySelectorAll("input:not([type=hidden]),textarea").forEach(x=>x.value="");
      ok.classList.add("on");ok.focus({preventScroll:true});ok.scrollIntoView({block:"nearest",behavior:"smooth"});
    }catch(x){
      $("out-txt").textContent=body;
      $("out-mail").href="mailto:"+EMAIL+"?subject="+encodeURIComponent("Enquiry: "+v("f-svc"))+"&body="+encodeURIComponent(body);
      $("out-wa").href=WA+"?text="+encodeURIComponent("Enquiry for TLG\n\n"+body);
      out.classList.add("on");out.scrollIntoView({block:"nearest",behavior:"smooth"});
    }finally{send.disabled=false;send.innerHTML=label}
  });
  const cp=$("out-copy");
  cp.addEventListener("click",async()=>{try{await navigator.clipboard.writeText("To: "+EMAIL+"\n\n"+body);cp.textContent="Copied"}catch(e){cp.textContent="Select the text above to copy"}setTimeout(()=>cp.textContent="Copy text",2500)});
}

if("IntersectionObserver" in window&&$("home")){
  const links=[...document.querySelectorAll(".nav>a,.nav .dd>a")];
  const sio=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){const id=e.target.id;links.forEach(a=>a.classList.toggle("on",(a.getAttribute("href")||"").endsWith("#"+id)))}},{rootMargin:"-45% 0px -50% 0px"});
  document.querySelectorAll("section[id]").forEach(s=>sio.observe(s));
}
}
