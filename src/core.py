import csv
def run(root):
 nodes=[('n1',23.4,48),('n2',24.1,51),('n3',29.8,70)];rows=[]
 for node,t,h in nodes:rows.append({'node':node,'temperature':t,'humidity':h,'packet_type':'ANOMALY_SUMMARY' if t>28 or h>65 else 'NORMAL_SUMMARY','payload_bytes':18})
 p=root/'artifacts/mesh_packets.csv';p.parent.mkdir(exist_ok=True)
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 return p
