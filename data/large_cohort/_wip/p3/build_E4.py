import build_E3, json, os
S=os.path.dirname(os.path.abspath(__file__))
extra={
 (2016,"FCB-2016-017"):" All work was at pilot scale; no product changes were made in the year.",
 (2017,"FCB-2017-007"):" Sensory testing used a trained panel of 12 and paired-comparison tests against unencapsulated flavour. The work ran entirely at pilot scale and no commercial seasoning changes were made in the year.",
 (2017,"FCB-2016-017"):" No production equipment was bought, and only pilot work is claimed.",
 (2018,"FCB-2017-003"):" Wire-cut transfer to production is excluded from the claim.",
 (2018,"FCB-2017-004"):" All trials ran in the Kelbridge pilot bakery, and no production changes were made.",
 (2019,"FCB-2017-003"):" All trials were in the Kelbridge pilot bakery, with trained-panel sensory checks at each stage.",
 (2019,"FCB-2017-004"):" Pilot runs covered five bar formats, with accelerated storage at 30 C and texture-analyser hardness measured monthly. Only work up to codification is claimed; packaging and shelf-life sign-off for launch were treated as routine.",
 (2019,"FCB-2019-006"):" Trained-panel difference-from-control tests (n = 40) were run after retort and after one month's storage. Sodium levels were confirmed by flame photometry on every pilot batch, and no production changes were made in the year.",
 (2020,"FCB-2019-006"):" The 30% target was not met, and the limit for this masking approach was recorded in the close-out report. Factory implementation and label changes were treated as production and excluded from the claim.",
 (2021,"FCB-2020-004"):" Set time was measured on a pilot sandwiching rig, and stand-up by compression testing at 25 C. The 50% target was not reached; the close-out report recorded seeding and deposit temperature as the critical controls for any later work.",
 (2022,"FCB-2021-008"):" Production use is excluded from the claim.",
 (2022,"FCB-2022-007"):" Work was confined to the pilot line.",
 (2023,"FCB-2023-007"):" Only pilot trials are claimed.",
}
for (fy,pid),t in extra.items():
    f=f"{S}/frags/{fy}/{pid}.json"; j=json.load(open(f)); j['overview']+=t; json.dump(j,open(f,'w'),indent=1,ensure_ascii=False)
f=f"{S}/frags/2020/FCB-2018-001.json"; j=json.load(open(f))
j['aif_brief']['baseline_facts'].append("Milk-protein stabilisation (10% protein) had raised particle Tg by 8 C, allowing 3 h conching at 48 C with 33% porosity retained (FY2019).")
json.dump(j,open(f,'w'),indent=1,ensure_ascii=False)
