"use client";

import { useState, useId } from "react";
import { formatNumber, Form, Panel, Resource, Table, useResource } from "./common";
import { FleetPlanner } from "./fleet";
import type { Route } from "./model";

function RouteDiagram({data, route, title}: {data:Route; route:number[]; title:string}) {
  const arrow = useId();
  const point = (index:number) => ({x:40+data.locations[index].x*4.8,y:18+data.locations[index].y*2.6});
  return <figure>
    <svg className="route-diagram" viewBox="0 0 525 270" role="img" aria-label={title + " with numbered stops and direction arrows"}>
      <defs><marker id={arrow} markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto">
        <path d="M0,0 L6,3 L0,6 Z" fill="#965a37"/>
      </marker></defs>
      {route.slice(1).map((destination,i)=>{
        const origin=route[i], a=point(origin), b=point(destination);
        const dx=b.x-a.x, dy=b.y-a.y;
        return <g key={i}>
          <line x1={a.x+dx*.08} y1={a.y+dy*.08} x2={a.x+dx*.89} y2={a.y+dy*.89} stroke="#965a37" strokeWidth="2" markerEnd={`url(#${arrow})`}/>
          <text x={(a.x+b.x)/2+5} y={(a.y+b.y)/2-5} fontSize="12" fill="#191d20" stroke="#f0ebdf" strokeWidth="3" paintOrder="stroke">{data.distance_matrix[origin][destination]} km</text>
        </g>;
      })}
      {route.slice(0,-1).map((index,i)=>{
        const {x,y}=point(index);
        return <g key={index}><circle cx={x} cy={y} r="10" fill="#29392b"/>
          <text x={x} y={y+4} textAnchor="middle" fontSize="11" fill="#fff">{i}</text>
          <text x={x+12} y={y-9} fontSize="12" fill="#191d20">{data.locations[index].name}</text></g>;
      })}
    </svg>
    <figcaption>{title}. 0 is the depot and return point. Arrows show direction. Labels on the lines are synthetic kilometres.</figcaption>
  </figure>;
}

function RouteSteps({data, route, title, capacity, shift}: {data:Route; route:number[]; title:string; capacity:number; shift:number}) {
  const legs=route.slice(1).map((to,i)=>({from:route[i],to,km:data.distance_matrix[route[i]][to]}));
  const km=legs.reduce((sum,leg)=>sum+leg.km,0);
  const service=5*(route.length-2), travel=2*km;
  const load=route.slice(1,-1).reduce((sum,id)=>sum+data.demands[id],0);
  return <section>
    <h3>{title}</h3>
    <RouteDiagram data={data} route={route} title={title}/>
    <Table heads={["From","To","Segment distance (synthetic km)","Travel (minutes)","Service after arrival (minutes)"]}
      rows={legs.map(({from,to,km})=>[data.locations[from].name,data.locations[to].name,km,2*km,to===0?0:5])}/>
    <p>Distance = {legs.map(leg=>leg.km).join(" + ")} = {km} synthetic kilometres. Travel = {km} × 2 = {travel} minutes.
      Service = {route.length-2} × 5 = {service} minutes. Total = {travel+service} minutes against a {shift}-minute shift ({travel+service<=shift?"within limit":"exceeds limit"}).</p>
    <p>Vehicle load = {load} crates. Capacity = {capacity}; capacity minus load = {capacity-load} crates ({capacity>=load?"within limit":"over capacity"}).</p>
  </section>;
}

export function Routing() {
  const [limits,setLimits]=useState({capacity:10,shift:120});
  const data=useResource<Route>(`/routes?capacity=${limits.capacity}&shift_minutes=${limits.shift}`);
  return <>
    <Panel title="Single Vehicle Route Optimisation">
      <p>Find a delivery sequence for one vehicle that serves the three fixed stops and returns to the depot within its load and shift limits. Fleet Recovery Planning below assigns editable orders across vehicles instead.</p>
      <p>The Capacitated Vehicle Routing Problem asks which vehicles should serve which stops and in what sequence, subject to capacity. Google OR-Tools searches mathematically for a feasible plan with a short distance. Exact enumeration checks every visit order for this three-stop fixture if the native extension cannot load. Neither solver is a machine learning model.</p>
      <Form run={async fields=>setLimits({capacity:Number(fields.get("capacity")),shift:Number(fields.get("shift"))})} success="Route request updated.">
        <label>Vehicle capacity in crates<input name="capacity" type="number" min="1" max="999" required defaultValue="10"/></label>
        <label>Shift limit in minutes<input name="shift" type="number" min="1" max="720" required defaultValue="120"/></label>
        <button>Calculate routes</button>
      </Form>
      <p>Capacity is the maximum crates the vehicle can carry. The shift limit includes travel and service. Calculate routes checks whether all stops fit both limits. A feasible route meets both limits. A failed search is reported without claiming an improved route.</p>
    </Panel>
    <Resource result={data}>{route=><>
      <Panel title="Baseline and solver route">
        <p><strong>Runtime solver:</strong> {route.engine==="enumeration"?"Exact enumeration fallback":"Native Google OR-Tools"}.
          {route.engine==="enumeration" && <> The native extension did not load. Windows Code Integrity can restrict it.</>}</p>
        {route.status==="no_solution" && <p role="status" className="notice error">No route found within the configured limits. Check total demand against capacity and travel plus service against the shift.</p>}
        <p>The baseline visits stops in the fixed input order. Savings below are baseline minus solver result; percentages divide the difference by the baseline. An infeasible baseline is only a reference.</p>
        <Table heads={["Measure","Baseline","Solver result","Absolute saving","Percentage improvement"]}
          rows={([["Distance (synthetic km)",route.baseline_km,route.distance_km],["Duration (minutes)",route.baseline_minutes,route.minutes]] as const).map(([name,before,after])=>
            [name,before,after??"Unavailable",after===undefined?"Unavailable":formatNumber(before-after),
              after===undefined?"Unavailable":formatNumber(100*(before-after)/before)+"%"])} />
        <p>Baseline is {route.baseline_feasible?"feasible":"infeasible"} under the active constraints.</p>
        <div className="split">
          <RouteSteps data={route} route={route.baseline} title="Baseline sequence" capacity={limits.capacity} shift={limits.shift}/>
          {route.route.length>0 && <RouteSteps data={route} route={route.route} title="Solver sequence" capacity={limits.capacity} shift={limits.shift}/>}
        </div>
      </Panel>
      <Panel title="Synthetic distance matrix">
        <p>Read each row as the origin and each location column as the destination. Values are fixed synthetic kilometres; Delivery demand is each stop's crates. The plot coordinates only illustrate this matrix. Fleet recovery computes rounded straight-line distance from editable coordinates when the selected coordinates differ from the original fixture.</p>
        <Table heads={["Origin",...route.locations.map(location=>location.name),"Delivery demand (crates)"]}
          rows={route.distance_matrix.map((row,i)=>[route.locations[i].name,...row,route.demands[i]])}/>
      </Panel>
    </>}</Resource>
    <FleetPlanner/>
  </>;
}
