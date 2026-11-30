# usage: python3 check_frags.py <tasks_X.json>  -- validates fragments for a group
import json,sys,os,re
S=os.path.dirname(os.path.abspath(__file__))
tasks=json.load(open(sys.argv[1])); bad=0
need={'project_name','programme','field_science_technology','dates','people','baseline_facts','advance_facts','uncertainties','work_chronology','outcome_and_boundary','era_notes','writer_only_plant','writer_only_hard_negative'}
for t in tasks:
    f=f"{S}/frags/{t['fy']}/{t['project_id']}.json"
    if not os.path.exists(f): print('MISSING',f); bad+=1; continue
    j=json.load(open(f)); ov=j.get('overview','')
    n=len(ov.split())
    if not 100<=n<=200: print('overview words',n,f); bad+=1
    a=j.get('aif_brief')
    if t['detailed_aif']:
        if not a or set(a)!=need: print('aif keys',f, a and set(a)^need); bad+=1; continue
        L=lambda k:len(a[k])
        for k,lo,hi in [('baseline_facts',5,8),('advance_facts',3,6),('uncertainties',3,5),('work_chronology',5,9),('outcome_and_boundary',3,5)]:
            if not lo<=L(k)<=hi: print(k,L(k),f); bad+=1
        if len(a['field_science_technology'].split())>35: print('field too long',f); bad+=1
        if t['hard_negative'] and not a['writer_only_hard_negative']: print('HN missing',f); bad+=1
        txt=json.dumps(a)
        if re.search(r'£|\bGBP\b',txt): print('money',f); bad+=1
    elif a: print('unexpected aif',f); bad+=1
    for old in ['Harrowfield','Northmoor','Bethany Coles','Achterberg','Calderwick','Brightwell']:
        if old in json.dumps(j): print('old name',old,f); bad+=1
print('OK' if not bad else f'{bad} problems', len(tasks))
