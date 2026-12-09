const assert=require("node:assert/strict");
const fs=require("node:fs/promises");
const {chromium}=require("playwright");

const base=process.env.TALENT_EVIDENCE_URL||"http://127.0.0.1:3108";
const person="Synthetic Portfolio Candidate";
const title="Synthetic Portfolio Reporting Analyst";
async function main(){
 const password=JSON.parse(await fs.readFile(".evidence-session.local","utf8")).password;
 const browser=await chromium.launch({headless:true,executablePath:process.env.SCIQ_CHROMIUM});
 const page=await browser.newPage({viewport:{width:1360,height:800}});
 const cdp=await page.context().newCDPSession(page);
 let scene=null, counter=0, writes=[];
 cdp.on("Page.screencastFrame", ({data,sessionId})=>{
   if(scene) writes.push(fs.writeFile("recording-frames/"+scene+"/"+String(counter++).padStart(5,"0")+".jpg",Buffer.from(data,"base64")));
   void cdp.send("Page.screencastFrameAck",{sessionId}).catch(()=>{});
 });
 const button=name=>page.getByRole("button",{name,exact:true});
 const section=name=>page.locator("section").filter({has:page.getByRole("heading",{name,exact:true})}).first();
 const go=(module,q="")=>page.goto(base+"/?module="+module+(q?"&q="+encodeURIComponent(q):""));
 const saved=()=>page.getByRole("status").filter({hasText:"Saved and recorded"}).waitFor();
 const hold=ms=>page.waitForTimeout(ms);
 async function start(key){
  await fs.mkdir("recording-frames/"+key,{recursive:true}); scene=key; counter=0;
  await cdp.send("Page.startScreencast",{format:"jpeg",quality:85,maxWidth:1360,maxHeight:800,everyNthFrame:2});
 }
 async function end(){
  await hold(550); await cdp.send("Page.stopScreencast"); scene=null; await Promise.all(writes); writes=[];
 }
 async function login(name){
  await page.goto(base+"/login");
  await page.getByLabel("Synthetic email").fill(name+"@example.test");
  await page.getByLabel("Password").fill(password);
  await button("Sign in").click(); await page.locator("nav").waitFor();
 }
 async function shot(key,selector=page.locator("main")){
  await selector.evaluate(el=>el.scrollIntoView({block:"start"}));
  await hold(170);
  const r=await selector.boundingBox();
  const x=Math.max(0,Math.round(r.x)), y=Math.max(0,Math.round(r.y));
  const w=Math.min(Math.round(r.width),1360-x), h=Math.min(Math.round(r.height),790-y);
  assert.ok(w>50&&h>40,key);
  await page.screenshot({path:"assets/images/"+key+".png",clip:{x,y,width:w,height:h},animations:"disabled"});
  console.log("Captured "+key);
 }
 async function select(locator,labelPart){
  const options=await locator.locator("option").evaluateAll(items=>items.map(x=>[x.value,x.textContent]));
  const selected=options.find(x=>x[1].includes(labelPart));
  assert.ok(selected,labelPart); await locator.selectOption(selected[0]); return Number(selected[0]);
 }
 async function next(row,status){
  await row.locator('select[name="status"]').selectOption(status);
  await row.getByRole("button",{name:"Record status"}).click();await saved();
 }
 const row=name=>section("Stored records").getByRole("row").filter({hasText:name}).first();
 const result={};
 try{
  await login("admin");
  await start("01-dashboard"); await go("dashboard");await shot("01-dashboard");await page.mouse.wheel(0,360);await end();
  await start("02-planning");await go("planning");await shot("02-planning",section("Aggregate staffing forecast"));
  await page.getByText(/View all 24 stored staffing observations/).click();
  await section("Aggregate staffing forecast").evaluate(el=>el.scrollIntoView()); await end();
  await page.getByLabel("Department",{exact:true}).fill("Portfolio Scenario Operations");
  await page.getByLabel("Positions requested").fill("2");
  await page.getByLabel("Business reason").fill("Support a synthetic reporting workload.");
  await button("Save staffing requirement").click(); await saved();

  await start("16-local-draft");await go("jobs");
  await select(page.getByLabel("Workforce requirement"),"Portfolio Scenario Operations");
  await page.getByLabel("Vacancy title",{exact:true}).pressSequentially(title,{delay:35});
  await page.getByLabel("Work skills, separated by commas").pressSequentially("Python, SQL, reporting",{delay:40});
  await button("Generate local draft").click();
  await page.getByText("Local Ollama draft",{exact:true}).waitFor({timeout:45000});
  await shot("16-local-draft",section("Save draft"));
  const description=section("Save draft").locator('textarea[name="description"]');
  result.draft=await description.inputValue();
  assert.ok(result.draft.length>30);
  await description.fill(result.draft+"\nReviewed for the synthetic portfolio case.");
  await button("Save draft").click();await saved();await next(row(title),"Open");
  await end();
  await go("jobs",title);await shot("03-jobs",section("Stored records"));

  await login("applicant");await start("04-portal");await go("portal");
  result.job=await select(page.getByLabel("Open vacancy"),title);
  await page.getByLabel("Synthetic name").pressSequentially(person,{delay:55});
  await page.getByLabel(/Optional text-based PDF/).setInputFiles("assets/images/synthetic-resume.pdf");
  await hold(500);await button("Submit synthetic application").click();await saved();
  await shot("04-portal",section("Stored records"));
  assert.equal((await page.request.get(base+"/?module=employees")).status(),403);await end();

  await login("recruiter");await start("06-skills");await go("skills");
  result.candidate=await select(page.locator('select[name="candidate"]'),person);
  await button("Retrieve skills evidence").click();
  await page.getByRole("heading",{name:"Advisory semantic passages"}).waitFor();
  await shot("06-skills",section("Review evidence"));
  result.skills=await section("Review evidence").locator("table").evaluateAll(t=>t.map(e=>Array.from(e.querySelectorAll("tbody tr"),r=>Array.from(r.querySelectorAll("th,td"),c=>c.innerText.trim()))));
  await end();

  await start("05-applications");await go("applications",person);
  await select(page.locator('select[name="id"]'),person);
  await page.getByLabel("Evidence reviewed or clarification needed").pressSequentially("Checked Python and SQL examples in the uploaded evidence.",{delay:20});
  await button("Record human review").click();await saved();await end();
  await go("applications",person);await shot("05-applications",section("Stored records"));

  await start("07-interviews");await go("interviews",person);
  await select(page.locator('select[name="candidate"]'),person);
  await page.getByLabel("Interview date").fill("2027-01-12");
  await page.getByLabel("Synthetic interviewer").fill("Synthetic reporting panel");
  await button("Schedule interview").click();await saved();await next(row(person),"Completed");await end();
  await go("interviews",person);await shot("07-interviews",section("Stored records"));

  await start("08-offers");await go("offers",person);
  await select(page.locator('select[name="candidate"]'),person);
  await page.getByLabel("Simulated terms").fill("Synthetic reporting role with a February onboarding plan.");
  await button("Save offer for human decision").click();await saved();await end();

  await login("manager");await start("09-onboarding");await go("offers",person);
  await next(row(person),"Approved");await next(row(person),"Accepted");
  await go("offers",person);await shot("08-offers",section("Stored records"));
  await go("employees",person);
  result.offer=await select(page.getByLabel("Approved offer"),person);
  await page.getByLabel("Start date").fill("2027-02-01");
  await page.getByLabel("Department",{exact:true}).fill("Portfolio Scenario Operations");
  await page.getByLabel("Human-confirmed work skills").fill("Python");
  await button("Create employee and onboarding tasks").click();await saved();
  await go("employees",person);await shot("10-employees",section("Stored records"));
  await go("onboarding",person);await next(row(person),"In progress");await next(row(person),"Completed");
  await go("onboarding",person);await shot("09-onboarding",section("Stored records"));await end();

  await go("leave");result.employee=await select(page.getByLabel("Active synthetic employee"),person);
  await page.getByLabel("First day").fill("2027-03-01");await page.getByLabel("Last day").fill("2027-03-02");
  await button("Record leave request").click();await saved();await next(row(person),"Approved");
  await go("leave",person);await shot("11-leave",section("Stored records"));
  await go("performance");await select(page.getByLabel("Active synthetic employee"),person);
  await page.getByLabel("Human-authored feedback").fill("Discussed reporting validation steps.");
  await page.getByLabel("Development goal").fill("Complete a SQL validation exercise.");
  await button("Save development record").click();await saved();await next(row(person),"Reviewed");
  await go("performance",person);await shot("12-performance",section("Stored records"));

  await start("13-learning");await go("learning");await shot("13-learning",section("Learning progress and priorities"));
  const gap=section("Compare training needs");
  await select(gap.getByLabel("Active synthetic employee"),person);
  await gap.getByLabel("Expected work skills, separated by commas").pressSequentially("Python, SQL",{delay:55});
  await gap.getByRole("button",{name:"Compare training needs"}).click();
  await section("Review evidence").getByText("SQL Foundations").waitFor();
  await shot("17-training-gap",section("Review evidence"));
  await end();

  await go("analytics");await shot("14-analytics",section("Workflow audit"));
  await start("15-assistant");await go("assistant");
  await page.getByLabel("Synthetic policy question").pressSequentially("When must new hires complete security training?",{delay:22});
  await button("Retrieve and answer").click();
  await page.getByText(/Local model, with cited synthetic policy evidence/).waitFor({timeout:40000});
  result.policy=await section("Review evidence").innerText();await shot("15-assistant",section("Review evidence"));await end();
  const denied=await page.request.get(base+"/health");
  result.health={status:denied.status(),body:await denied.json()};
  await fs.writeFile("assets/charts/final-browser-evidence.json",JSON.stringify(result,null,2));
  console.log("Verified linked candidate",result.candidate,"job",result.job,"offer",result.offer,"employee",result.employee);
 }finally{await browser.close();}
}
main().catch(error=>{console.error(error);process.exitCode=1});
