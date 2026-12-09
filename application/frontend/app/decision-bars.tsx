import { formatNumber } from "./common";

export function DecisionBars({rows, threshold, suffix = ""}: {
  rows: {label:string; value:number; warning?:boolean}[]; threshold?:number; suffix?:string;
}) {
  const max = Math.max(1, threshold ?? 0, ...rows.map(row => row.value));
  return <div className="policy-bars">
    {rows.map(({label,value,warning}) => <div className="policy-bar" key={label}>
      <span>{label}</span>
      <div className="policy-track" aria-hidden="true">
        <span className="policy-fill" style={{width:Math.max(0,value/max*100)+"%", background:warning?"#943b29":undefined}} />
        {threshold !== undefined && <span className="policy-threshold" style={{left:threshold/max*100+"%"}} />}
      </div>
      <strong>{formatNumber(value)}{suffix}</strong>
    </div>)}
  </div>;
}
