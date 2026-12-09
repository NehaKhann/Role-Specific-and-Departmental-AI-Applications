const assert=require("node:assert/strict");
const fs=require("node:fs/promises");
const {chromium}=require("playwright");
const base=process.env.C360_URL||"http://127.0.0.1:3113";
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.C360_CHROMIUM});
 try{
 const page=await browser.newPage({viewport:{width:1360,height:790},deviceScaleFactor:1});
 const cdp=await page.context().newCDPSession(page);
 let key=null, counter=0, pending=[];
 cdp.on("Page.screencastFrame",({data,sessionId})=>{
  if(key)pending.push(fs.writeFile("recording-frames/"+key+"/"+String(counter++).padStart(5,"0")+".jpg",Buffer.from(data,"base64")));
  void cdp.send("Page.screencastFrameAck",{sessionId}).catch(()=>{});
 });
 const routes=["dashboard","leads","scoring","pipeline","crm","forecast","campaigns","studio","segments","campaign-analytics","feedback","sentiment","tickets","chatbot","experience"];
 const demos={
  scoring:["Score lead","engagement","82",/Estimated conversion/],
  studio:["Generate local draft","audience","warehouse operations managers",/Editable local draft/],
  sentiment:["Analyse sentiment","feedback","The update broke our exports. Support was slow and frustrating.",/Negative/],
  chatbot:["Retrieve and answer","question","How many days after delivery can I return unopened hardware?",/\[CS-01\]/],
 };
 const evidence={};
 for(const [i,route] of routes.entries()){
  await fs.mkdir("recording-frames/"+route,{recursive:true});
  key=route;counter=0;
  await cdp.send("Page.startScreencast",{format:"jpeg",quality:86,maxWidth:1360,maxHeight:790,everyNthFrame:2});
  const response=await page.goto(base+"/?module="+route);
  assert.equal(response.status(),200);
  assert.equal(await page.getByRole("region",{name:"How to read this module"}).count(),1);
  const demo=demos[route];
  if(demo){
   const [label,name,value,expect]=demo;
   const field=page.locator('[name="'+name+'"]');
   if(name==="engagement")await field.fill(value);
   else {await field.fill("");await field.pressSequentially(value,{delay:12});}
   await page.getByRole("button",{name:label,exact:true}).click();
   const result=page.locator("#result");
   await result.waitFor({timeout:50000});
   assert.match(await result.innerText(),expect);
   await result.evaluate(el=>el.scrollIntoView({block:"center"}));
   await page.waitForTimeout(700);
   const responseText=route==="studio"?await result.locator("textarea").inputValue():await result.innerText();
   evidence[route]={input:value,response:responseText};
   if(route==="studio")evidence[route].prompt=await result.locator("pre").textContent();
   await page.screenshot({path:"assets/images/"+String(i+1).padStart(2,"0")+"-"+route+".png"});
  }else{
   await page.screenshot({path:"assets/images/"+String(i+1).padStart(2,"0")+"-"+route+".png"});
   const filter=page.getByRole("searchbox",{name:"Filter records"}).first();
   if(await filter.count()){
    await filter.evaluate(el=>el.scrollIntoView({block:"center",behavior:"instant"}));
    await filter.pressSequentially("Alder",{delay:40});
    await page.waitForTimeout(200);
    assert.ok((await page.locator("[data-count]").first().innerText()).includes("records"));
    await filter.fill("");
   }
  }
  if(["pipeline","campaigns","tickets"].includes(route)){
    await page.locator("[data-simulation]").selectOption("Escalate an exception");
    await page.getByRole("button",{name:"Preview",exact:true}).click();
    assert.match(await page.locator("[data-message]").innerText(),/No records were changed/);
  }
  await cdp.send("Page.stopScreencast");key=null;
  await Promise.all(pending);pending=[];
  console.log("Verified and captured "+route);
 }
 await page.setViewportSize({width:390,height:844});
 await page.goto(base+"/?module=tickets");
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 evidence.browser={modules:routes.length,mobile_width:390,simulations_checked:3,passed:true};
 await fs.writeFile("data/verified_demo.json",JSON.stringify(evidence,null,2)+"\n");
 }finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1});
