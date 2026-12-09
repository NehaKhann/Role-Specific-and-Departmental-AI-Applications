const fs=require("node:fs/promises");
const {chromium}=require("playwright");
const routes={"01-dashboard":"dashboard","16-local-draft":"jobs","04-portal":"portal","06-skills":"skills","05-applications":"applications","07-interviews":"interviews","09-onboarding":"onboarding","13-learning":"learning","02-planning":"planning","15-assistant":"assistant"};
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.SCIQ_CHROMIUM});
 const page=await browser.newPage({viewport:{width:1040,height:590}});
 const base=process.env.TALENT_EVIDENCE_URL??"http://127.0.0.1:3103";
 try{
 await page.goto(base+"/login");
 await page.getByLabel("Synthetic email").fill("admin@example.test");
 await page.getByLabel("Password").fill(process.env.TALENT_EVIDENCE_PASSWORD??JSON.parse(await fs.readFile(".evidence-session.local","utf8")).password);
 await page.getByRole("button",{name:"Sign in",exact:true}).click();
 await page.locator("nav").waitFor();
 for (const [name,module] of Object.entries(routes)){
  await page.goto(base+"/?module="+module);
  if (module==="skills"){
   await page.locator('select[name="candidate"]').selectOption("1");
   await page.getByRole("button",{name:"Retrieve skills evidence"}).click();
   await page.getByRole("heading",{name:"Advisory semantic passages"}).waitFor();
  }else if(module==="assistant"){
   await page.getByLabel("Synthetic policy question").fill("When must a new hire finish security training?");
   await page.getByRole("button",{name:"Retrieve and answer"}).click();
   await page.getByRole("heading",{name:"Retrieved passages"}).waitFor();
  }else if(module==="learning"){
   const form=page.locator('form').filter({has:page.getByRole("button",{name:"Compare training needs"})});
   await form.locator("select").selectOption("2");
   await form.locator('input[name="required"]').fill("Python, SQL");
   await form.getByRole("button",{name:"Compare training needs"}).click();
   await page.getByRole("heading",{name:"Review evidence"}).waitFor();
  }
  const dir="recording-frames/"+name;
  await fs.mkdir(dir,{recursive:true});
  const height=await page.evaluate(()=>Math.min(720,document.documentElement.scrollHeight-innerHeight));
  for(let i=0;i<16;i++){
   await page.evaluate(y=>scrollTo(0,y),Math.max(0,Math.round(height*i/15)));
   await page.screenshot({path:dir+"/"+String(i).padStart(2,"0")+".jpg",type:"jpeg",quality:73});
  }
  console.log("Recorded "+module);
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1;});
