const API = "http://127.0.0.1:8000/api";
const grid = document.getElementById("projectGrid");
const searchInput = document.getElementById("searchInput");
const category = document.getElementById("category");
const modal = document.getElementById("modal");
const modalTitle = document.getElementById("modalTitle");
const authForm = document.getElementById("authForm");
const authMessage = document.getElementById("authMessage");
let mode = "login";

const demoProjects = [
  {id:1,title:"طراحی سایت صرافی مانند نوبیتکس",description:"یک پلتفرم حرفه‌ای خرید و فروش ارز دیجیتال با پنل کاربری و API.",budget_min:300000,budget_max:500000,deadline_days:120,category:"طراحی سایت",tags:["HTML","CSS","JavaScript","API"]},
  {id:2,title:"طراحی رابط کاربری اپلیکیشن مالی",description:"طراحی UI/UX مدرن برای اپلیکیشن فین‌تک با تمرکز روی تجربه کاربری.",budget_min:800000,budget_max:1500000,deadline_days:25,category:"UI/UX",tags:["Figma","UI/UX","Prototype"]},
  {id:3,title:"توسعه پنل مدیریت با Django",description:"پیاده‌سازی داشبورد مدیریتی امن با REST API، احراز هویت و دیتابیس.",budget_min:1200000,budget_max:2500000,deadline_days:40,category:"برنامه نویسی",tags:["Python","Django","REST"]},
  {id:4,title:"ساخت وب‌سایت شخصی حرفه‌ای",description:"سایت شخصی سریع، ریسپانسیو و SEO-friendly برای برند شخصی.",budget_min:500000,budget_max:900000,deadline_days:15,category:"طراحی سایت",tags:["React","SEO","CSS"]},
  {id:5,title:"ساخت اپلیکیشن فروشگاهی",description:"اپلیکیشن فروشگاهی با سبد خرید، پرداخت و پنل مدیریت.",budget_min:2500000,budget_max:4500000,deadline_days:60,category:"اپلیکیشن",tags:["Flutter","API","Payment"]},
  {id:6,title:"طراحی لندینگ پیج کمپین",description:"لندینگ پرسرعت با انیمیشن‌های ظریف و نرخ تبدیل بالا.",budget_min:400000,budget_max:750000,deadline_days:10,category:"طراحی سایت",tags:["Landing","Motion","HTML"]}
];

function money(n){return new Intl.NumberFormat("fa-IR").format(n)+" تومان"}
function render(projects){
  grid.innerHTML = projects.map(p => `
    <article class="project">
      <div class="project-top"><span class="badge">${p.category}</span><button class="heart" data-id="${p.id}">♡</button></div>
      <h3>${p.title}</h3><p>${p.description}</p>
      <div class="tags">${(p.tags||[]).slice(0,4).map(t=>`<span class="tag">${t}</span>`).join("")}</div>
      <div class="project-footer">
        <div class="budget"><small>بودجه</small><b>${money(p.budget_min)} تا ${money(p.budget_max)}</b></div>
        <div class="budget"><small>زمان</small><b>${p.deadline_days} روز</b></div>
      </div>
    </article>`).join("");
  document.querySelectorAll(".heart").forEach(btn=>btn.onclick=()=>btn.textContent=btn.textContent==="♡"?"♥":"♡");
}
async function loadProjects(){
  try{
    const q=encodeURIComponent(searchInput.value.trim());
    const cat=encodeURIComponent(category.value);
    const res=await fetch(`${API}/projects/?q=${q}&category=${cat}`);
    if(!res.ok) throw new Error();
    const data=await res.json();
    render(data.results || data);
  }catch{filterDemo()}
}
function filterDemo(){
  const q=searchInput.value.trim().toLowerCase(), c=category.value;
  render(demoProjects.filter(p=>(!q||p.title.toLowerCase().includes(q)||p.description.toLowerCase().includes(q))&&(!c||p.category===c)));
}
searchInput.addEventListener("input",filterDemo);category.addEventListener("change",filterDemo);
render(demoProjects);

function openAuth(nextMode){
  mode=nextMode; modalTitle.textContent=mode==="login"?"ورود به حساب":"ساخت حساب جدید";
  document.getElementById("email").style.display=mode==="login"?"none":"block";
  authMessage.textContent="";modal.classList.add("show");
}
["loginBtn"].forEach(id=>document.getElementById(id).onclick=()=>openAuth("login"));
["registerBtn","startBtn","ctaBtn"].forEach(id=>document.getElementById(id).onclick=()=>openAuth("register"));
document.getElementById("browseBtn").onclick=()=>document.getElementById("projects").scrollIntoView({behavior:"smooth"});
document.getElementById("closeModal").onclick=()=>modal.classList.remove("show");
modal.onclick=e=>{if(e.target===modal)modal.classList.remove("show")};

authForm.onsubmit=async e=>{
  e.preventDefault();
  const username=document.getElementById("username").value, password=document.getElementById("password").value, email=document.getElementById("email").value;
  try{
    if(mode==="register"){
      const r=await fetch(`${API}/auth/register/`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({username,password,email})});
      if(!r.ok) throw new Error("ثبت‌نام انجام نشد.");
      authMessage.textContent="حساب ساخته شد. حالا وارد شو.";
      mode="login";modalTitle.textContent="ورود به حساب";document.getElementById("email").style.display="none";
      return;
    }
    const r=await fetch(`${API}/auth/token/`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({username,password})});
    const data=await r.json(); if(!r.ok) throw new Error("نام کاربری یا رمز عبور اشتباه است.");
    localStorage.setItem("access",data.access);localStorage.setItem("refresh",data.refresh);
    authMessage.textContent="ورود موفق بود ✓";
    setTimeout(()=>modal.classList.remove("show"),700);
  }catch(err){authMessage.textContent=err.message}
};
