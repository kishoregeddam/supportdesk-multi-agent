import json,time,statistics
from pathlib import Path
from agents.orchestrator import Orchestrator
def run():
 cases=[json.loads(x) for x in Path("eval/dataset.jsonl").read_text().splitlines() if x.strip()]
 app=Orchestrator(use_bedrock=False); ok=[]; ms=[]
 for c in cases:
  t=time.perf_counter(); result=app.handle(c["query"],"cust_1001",{"support:read","support:refund:request"},[])
  ms.append((time.perf_counter()-t)*1000); ok.append(result.agent==c["expected_agent"])
 report={"cases":len(cases),"routing_accuracy":round(sum(ok)/len(ok),4),"mean_latency_ms":round(statistics.mean(ms),3),"p95_latency_ms":round(sorted(ms)[min(len(ms)-1,int(len(ms)*.95))],3),"estimated_model_cost_usd":0.0,"cost_note":"Deterministic evaluation; no model tokens billed."}
 print(json.dumps(report,indent=2)); return 0 if report["routing_accuracy"]>=.90 else 1
if __name__=="__main__": raise SystemExit(run())
