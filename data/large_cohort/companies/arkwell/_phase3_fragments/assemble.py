import json, re
from pathlib import Path

HERE = Path(__file__).parent
ROOT = Path("/var/web/r_and_d/data/large_cohort")
spec = json.load(open(ROOT / "spec.json"))
co = [c for c in spec["companies"] if c["slug"] == "arkwell"][0]

frag = {}
for g in "ABCDEF":
    for k, v in json.load(open(HERE / f"{g}.json")).items():
        assert k not in frag, k
        frag[k] = v

RENAMES = [("Priya Ramanathan", "Meenakshi Raghavan"), ("Ramanathan", "Raghavan"),
           ("Kofi Mensah-Boateng", "Ebo Quansah"), ("Mensah-Boateng", "Quansah"), ("Kofi Mensah", "Ebo Quansah"),
           ("Tomasz Wierzbicki", "Jakub Sobczak"), ("Wierzbicki", "Sobczak"),
           ("Fiona Gallacher", "Fiona Laidlaw"), ("Gallacher", "Laidlaw"),
           ("Rachel Ingham", "Rachel Dunstable"), ("Ingham", "Dunstable"), ("Achterberg", "Oosterhuis")]

def rename(o):
    s = json.dumps(o, ensure_ascii=False)
    for a, b in RENAMES:
        s = s.replace(a, b)
    return json.loads(s)

STYLE = ("In-house group tax team, writing in Arkwell's internal, factual, programme-office style. Each project reads like "
         "a gate-review record: dated baseline with named published methods and Arkwell's own prior-year numbers, "
         "measurable targets, technical uncertainties stated with why a competent professional could not resolve them, "
         "a dated chronology including failures, and an explicit technical-close or year-end boundary saying what was "
         "excluded. Plain UK English, measured tone, no marketing language or buzzwords, no '£' amounts. Names the "
         "competent professional for each project.")

CTX = {
2016: "Arkwell Aerospace & Defence plc is a listed UK aerospace and defence group (turnover about £5.2bn, 31,500 staff, about 3,900 in R&D) headquartered at Hallambridge. It has four divisions: civil Aerostructures at Thornmere; Avionics & Radar at Wyncote; Propulsion & Power (APUs, small gas turbines, fuel systems) at Kelderby and Brackenford; and Defence Support, which maintains transport and trainer fleets. 2016 was a steady year with record civil build rates and a new air-traffic surveillance radar programme. The CTO, Dr Eleanor Whitcombe, runs a 'Lighter, Fewer Parts' strategy, putting the largest spend into thermoplastic composites and additive manufacturing, alongside the GaN surveillance radar and a lean-burn APU combustor. R&D is stage-gated: each project has a named lead and a chartered technical reviewer, and a 'technical close' gate ends R&D booking. The claim is an RDEC claim prepared in-house by the group tax team (Group Head of Tax James Thornycroft; R&D Tax Manager Rachel Dunstable). Staff costs come from weekly ERP time bookings on codes flagged 'R&D: qualifying', confirmed by technical reviewers at year end, with a stratified 15% sample of projects by value checked against gate records. The method was agreed in writing with the Customer Compliance Manager in March 2016. The claim covers 303 projects; the AIF details the 10 largest.",
2017: "Arkwell had a strong 2017 (turnover about £5.36bn, 31,800 staff, about 4,000 in R&D). Civil aerostructures build rates peaked, and activist shareholders began pressing for separation of the civil division. R&D under CTO Dr Eleanor Whitcombe continued to centre on thermoplastic composites, additive manufacturing, the GaN surveillance radar, wind-farm radar clutter mitigation and the lean-burn APU combustor. Several projects reached their 'technical close' gate during the year, notably the LPBF titanium bracket project in June; later production qualification was booked to production codes and excluded. Smaller exploratory projects reflected the period: a distributed-ledger trial for part provenance (abandoned) and an augmented-reality harness trial (stopped). Grace Adeyemi joined as R&D Programme Office Manager and tightened gate records: every technical close now needs the technical reviewer's signature before codes are switched. The RDEC claim is prepared in-house by the group tax team (James Thornycroft, Rachel Dunstable) using the CCM-agreed method from 2016, unchanged: ERP time bookings on qualifying codes, technical-reviewer confirmation and a stratified 15% sample. The claim covers 372 projects; the AIF details the 10 largest.",
2018: "In March 2018 Arkwell announced it would demerge its civil aerostructures division; preparation costs of about £58m reduced profit (turnover about £5.49bn, 32,200 staff, about 4,050 in R&D). The thermoplastic composites programme ran its final year inside Arkwell, completing a 6 m wing-skin demonstrator and a welded fuselage panel; this programme transfers to the hive-down subsidiary on 1 January 2019. New programmes began under CTO Dr Eleanor Whitcombe: digital twins and model-based engineering (structural fatigue twin for the transport and trainer fleets the group supports) and power and thermal management for more-electric aircraft (a MW-class embedded generator). The lean-burn APU combustor and the GaN surveillance radar remained the largest projects. The RDEC claim is prepared in-house by the group tax team (James Thornycroft, Rachel Dunstable) using the CCM-agreed method, unchanged. Ahead of the demerger the team mapped every project to a division and told the CCM about the planned hive-down in September 2018. The claim covers 326 projects; the AIF details the 10 largest.",
2019: "2019 was Arkwell's first year after the demerger of its civil aerostructures division. On 1 January 2019 the civil business, including the whole thermoplastic composites programme, its Thornmere staff and Dr Meenakshi Raghavan, was hived down into a new subsidiary, which was demerged and listed as Halvergate Aerostructures plc on 1 May 2019. About 8,500 staff left, 950 of them in R&D. Continuing turnover was about £3.86bn with 23,400 staff and about 3,050 in R&D, so the claim is smaller than in 2018. No civil aerostructures R&D appears in this claim. Arkwell now focuses on avionics and radar, propulsion and power, and defence support. The digital twin, GaN radar and APU programmes continued, and new projects began: a multifunction airborne weather and traffic radar aperture, an avian hazard radar for airports and a recuperated APU. The RDEC claim is prepared in-house by the group tax team (James Thornycroft, Rachel Dunstable). The method was re-agreed with the CCM in June 2019 with no change in substance: the same sampling, a clarification that shared central-lab staff are apportioned by bookings, and no Halvergate costs after 1 January. The claim covers 303 projects; the AIF details the 10 largest.",
2020: "COVID-19 hit civil aviation hard in 2020: APU and spares sales fell by about a third, while defence support and air-traffic radar held up (turnover about £3.94bn, 23,100 staff, about 3,300 in R&D). Richard Haverstock retired as CEO in June and Catherine Mallory, previously head of Avionics & Radar, became CEO in July. Arkwell kept its R&D budget while cutting other costs. Engineers worked remotely where possible, and some test and site work was delayed by weeks. The structural fatigue twin and the MW-class generator reached their peaks, hydrogen-capable combustion and a rotating detonation (pressure-gain) combustor started, and the lean-burn combustor, GaN surveillance radar and LPBF combustor liners reached technical close. Nadia Farouk took over as R&D Tax Manager in July from Rachel Dunstable, who moved to Group Treasury. The in-house method is unchanged and CCM-agreed. The RDEC claim is split pro rata across the 12% (to 31 March) and 13% (from 1 April) rate bands. The claim covers 396 projects; the AIF details the 10 largest.",
2021: "Civil markets recovered slowly in 2021 while defence support grew (turnover about £4.05bn, 23,600 staff, about 3,450 in R&D). Dr Eleanor Whitcombe retired as CTO in August, and Prof. Daniel Oosterhuis, an aerothermodynamicist, joined in September. He formed two programmes: High-Temperature Materials and Aerothermal research, and Autonomy Assurance for uncrewed aircraft in shared airspace. The additive manufacturing programme closed with its knowledge codified in the group AM standard. The project count rose to 574 because large programmes were split into smaller work packages to report against a government grant and a new university partnership, not because scope grew. The MW-class generator ran a 12-month phase co-funded by a UK government aerospace technology grant with two university partners; as a large company Arkwell claims its own qualifying costs on this work under RDEC, and the grant is disclosed. The RDEC claim is prepared in-house by the group tax team (James Thornycroft, Nadia Farouk) using the unchanged CCM-agreed method; the grant agreement is cross-referenced in the working papers. The AIF details the 10 largest projects.",
2022: "In 2022 turnover rose to about £4.31bn (24,500 staff, about 3,600 in R&D), although energy prices and supply shortages squeezed margins. Olivia Brandreth replaced Martin Kershaw as CFO in April. The work-package structure introduced in 2021 peaked at 702 projects. A sustainable aviation fuel compatibility programme began under Dr Saoirse Kinsella. In November the rotating detonation combustor project was abandoned after liquid-fuel detonation could not be sustained within wall thermal limits; the negative result was documented and costs stop at abandonment. The recuperated APU reached technical close in October. Transformer models entered avionics network intrusion-detection work. The digital twin, multifunction radar aperture, high-temperature materials and autonomy assurance projects were the largest. The RDEC claim is prepared in-house by the group tax team (James Thornycroft, Nadia Farouk) using the unchanged CCM-agreed method. The team began preparing for the data and cloud cost category that applies from April 2023. The AIF details the 10 largest projects.",
2023: "Defence demand rose sharply across Europe in 2023. Arkwell won fleet-support extensions and airspace-surveillance radar orders, turnover rose 14% to about £4.92bn, and the group hired 2,300 people (26,800 staff, about 4,150 in R&D). R&D spend rose accordingly. High-temperature materials and aerothermal research became the largest programme (CMC leading edges and short-duration wind-tunnel measurement methods). Dr Helen Strachan retired in June, and Dr Ebo Quansah became Head of Radar and RF. The structural fatigue twin, flight-loads twin and MW-class generator reached technical close, and a hybrid-electric APU project began. The RDEC claim is split pro rata across 13% (to 31 March) and 20% (from 1 April). Data and cloud costs are claimed from April 2023 only for compute used directly in R&D (simulation and model training); production twin hosting is booked to a separate cost centre and excluded. The tax team (James Thornycroft, Nadia Farouk) sent the CCM a memo in May 2023 setting out this treatment; the method is otherwise unchanged. The claim covers 458 projects; the AIF details the 10 largest.",
2024: "Turnover reached about £5.23bn in 2024 (27,900 staff, about 4,000 in R&D). Some engineers moved from R&D to delivering the larger defence-support and radar order book, so R&D spend fell slightly from 2023. The hydrogen-capable APU combustor and SAF fuel-gauging work reached technical close, and the power and thermal programme had ended in 2023. The largest projects were CMC leading edges, the multifunction airborne radar aperture, wind-tunnel measurement methods, and run-time assurance and detect-and-avoid flight trials for uncrewed aircraft. This is Arkwell's last RDEC period at 20%; the in-house tax team (James Thornycroft, Nadia Farouk) uses the unchanged CCM-agreed method. Data and cloud costs are limited to R&D compute, and production hosting is excluded. Detect-and-avoid encounters with crewed aircraft and run-time assurance flight trials took place in segregated airspace at Saltfleet Ness. Post-quantum authentication work for air-ground data links followed the final standards published in August 2024. The claim covers 451 projects; the AIF details the 10 largest.",
2025: "2025 is Arkwell's first merged-scheme period, beginning 1 January 2025. Turnover was about £5.58bn with profit before tax about £541m (28,600 staff, about 3,950 in R&D). High-temperature materials and aerothermal research, autonomy assurance and SAF compatibility were the largest programmes. The hybrid-electric APU, elastomer seal and avian radar projects reached technical close. The in-house tax team (James Thornycroft, Nadia Farouk) took conservative merged-scheme positions. R&D performed under customer contracts where the customer intended or contemplated the R&D is excluded, so only self-funded R&D and work outside contracted scope is claimed. An overseas high-enthalpy wind-tunnel campaign is excluded because no qualifying exception applied. Data and cloud costs remain limited to R&D compute. The method is otherwise unchanged from that agreed with the CCM, and these positions were presented to the CCM in a pre-filing meeting. Project texts state where R&D ended at a technical-close gate and that later production or certification work is excluded. The claim covers 417 projects; the AIF details the 10 largest.",
}

BANNED = re.compile(r"missile|weapon|munition|warhead|seeker|combat|electronic warfare|counter-drone|counter-UAS|propellant|energetic material|interceptor|stockpile|\bstrike\b(?<!bird-strike)", re.I)
OLD = re.compile(r"Ramanathan|Mensah|Wierzbicki|Gallacher|Ingham|Achterberg")
ANACH = {  # term -> first FY allowed
    "transformer": 2022, "LLM": 2024, "large language model": 2023, "ChatGPT": 2023, "agentic": 2024,
    "post-quantum": 2023, "generative AI": 2023, "GenAI": 2023, "foundation model": 2022,
}

problems = []
for y in co["years"]:
    fy = y["fy"]
    ctx = CTX[fy]
    n = len(ctx.split())
    if not 150 <= n <= 250:
        problems.append((fy, "context words", n))
    ovs, aifs = [], []
    for p in sorted(y["top20_projects"], key=lambda p: p["rank"]):
        k = f"{p['project_id']}|{fy}"
        f = frag.get(k)
        if f is None or not f.get("overview"):
            problems.append((fy, "missing overview", k)); continue
        ovs.append({"rank": p["rank"], "project_id": p["project_id"], "name": p["name"], "value": p["value"],
                    "programme_id": p["programme_id"], "overview": f["overview"]})
        if p["rank"] <= 10:
            a = f.get("aif")
            if not a:
                problems.append((fy, "missing aif", k)); continue
            b = {"rank": p["rank"], "project_id": p["project_id"], "project_name": p["name"], "value": p["value"]}
            b.update(a)
            if p.get("hard_negative") and not b.get("writer_only_hard_negative"):
                problems.append((fy, "hard negative guidance missing", k))
            if not p.get("hard_negative") and b.get("writer_only_hard_negative"):
                problems.append((fy, "unexpected hn guidance", k))
            if p.get("plant"):
                problems.append((fy, "unexpected plant", k))
            aifs.append(b)
    out = {
        "claim_id": y["claim_id"], "fy": fy, "period": f"{y['period_start']} to {y['period_end']}",
        "company_context": ctx, "adviser": co["adviser_name"], "adviser_style": STYLE,
        "overviews": ovs, "aif_briefs": aifs,
    }
    out = rename(out)
    s = json.dumps(out, ensure_ascii=False)
    body = json.dumps({"o": out["overviews"], "a": out["aif_briefs"]}, ensure_ascii=False)
    if "£" in body:
        problems.append((fy, "pound sign in project text"))
    for m in set(x.group(0).lower() for x in BANNED.finditer(s)):
        problems.append((fy, "banned term", m))
    if OLD.search(s):
        problems.append((fy, "old name", OLD.search(s).group(0)))
    for term, first in ANACH.items():
        if fy < first:
            for a in out["aif_briefs"] + out["overviews"]:
                txt = json.dumps({k: v for k, v in a.items() if k != "era_notes"}, ensure_ascii=False)
                if re.search(re.escape(term), txt, re.I):
                    problems.append((fy, "anachronism", term, a["project_id"]))
    assert len(out["overviews"]) == 20 and len(out["aif_briefs"]) == 10, (fy, len(ovs), len(aifs))
    d = ROOT / "companies" / "arkwell" / str(fy)
    d.mkdir(parents=True, exist_ok=True)
    (d / "brief.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    json.load(open(d / "brief.json"))
    print(fy, "ok", len(ovs), "overviews", len(aifs), "aif", n, "context words")
for p in problems:
    print("PROBLEM", p)
