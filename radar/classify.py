"""Classification rules for location, technology relevance, experience, sponsorship and job type."""
from __future__ import annotations

import re
from typing import Any

from .util import lower_norm, norm_space, truncate

# ---------------------------------------------------------------------------
# Republic of Ireland places (cities, towns, counties). Northern Ireland and
# foreign locations are matched separately and rejected.
# ---------------------------------------------------------------------------
IE_PLACES = [
    # Cities and large towns
    "dublin", "cork", "galway", "limerick", "waterford", "kilkenny", "athlone", "sligo",
    "castlebar", "ballina", "westport", "naas", "newbridge", "kildare", "navan", "drogheda",
    "dundalk", "bray", "greystones", "wicklow", "ennis", "shannon", "tralee", "killarney",
    "letterkenny", "clonmel", "nenagh", "thurles", "tipperary", "portlaoise", "mullingar",
    "tullamore", "longford", "roscommon", "carrick-on-shannon", "carrick on shannon", "cavan",
    "monaghan", "carlow", "wexford", "louth", "meath", "offaly", "laois", "leitrim", "mayo",
    "clare", "kerry", "donegal", "waterford city", "cork city", "galway city", "limerick city",
    "dublin city", "blanchardstown", "tallaght", "swords", "malahide", "howth", "clondalkin",
    "leixlip", "maynooth", "celbridge", "kinnegad", "ballinasloe", "tuam", "orannmore", "oranmore",
    "ballybrit", "ringaskiddy", "little island", "carrigaline", "cobh", "midleton", "youghal",
    "bantry", "clonakilty", "skibbereen", "kinsale", "charleville", "mallow", "fermoy",
    "cashel", "cahir", "roscrea", "birr", "edenderry", "banagher", "athenry", "gort", "loughrea",
    "ballincollig", "douglas", "mahone", "blackrock", "dun laoghaire", "dundrum", "sandyford",
    "cherrywood", "citywest", "park west", "north wall", "grand canal", "silicon docks",
    "belfast", "derry", "londonderry", "lisburn", "newry", "armagh", "enniskillen", "omagh", "coleraine",
]
IE_COUNTIES = {
    "dublin", "cork", "galway", "limerick", "waterford", "kilkenny", "westmeath", "sligo",
    "mayo", "kildare", "meath", "wicklow", "clare", "kerry", "donegal", "tipperary", "laois",
    "offaly", "longford", "roscommon", "leitrim", "cavan", "monaghan", "carlow", "wexford", "louth",
}

NON_ROI_PLACES = [
    "belfast", "derry", "londonderry", "lisburn", "newry", "armagh", "enniskillen", "omagh",
    "coleraine", "northern ireland", "united kingdom", "england", "scotland", "wales", "london",
    "manchester", "birmingham", "bristol", "leeds", "edinburgh", "glasgow", "cambridge, uk",
    "oxford, uk", "united states", "u.s.a", "usa", "canada", "toronto", "vancouver", "india",
    "bangalore", "bengaluru", "hyderabad", "pune", "mumbai", "delhi", "noida", "gurgaon",
    "poland", "warsaw", "krakow", "wroclaw", "germany", "berlin", "munich", "france", "paris",
    "spain", "madrid", "barcelona", "netherlands", "amsterdam", "portugal", "lisbon", "italy",
    "milan", "romania", "bucharest", "bulgaria", "sofia", "mexico", "brazil", "argentina",
    "australia", "sydney", "singapore", "japan", "tokyo", "china", "shanghai", "philippines",
    "south africa", "israel", "tel aviv", "switzerland", "zurich", "sweden", "stockholm",
    "denmark", "copenhagen", "norway", "oslo", "finland", "helsinki", "belgium", "brussels",
    "austria", "vienna", "czech", "prague", "hungary", "budapest", "ukraine", "estonia", "latvia",
    "lithuania", "nigeria", "kenya", "egypt", "dubai", "uae", "saudi arabia", "turkey", "istanbul",
]
US_STATE_AFTER_DUBLIN = (
    r"(?:ohio|oh|california|ca|texas|tx|georgia|ga|virginia|va|north carolina|nc|washington|wa|"
    r"pennsylvania|pa|michigan|mi|minnesota|mn|indiana|in|iowa|ia|kentucky|ky|new jersey|nj|"
    r"wisconsin|wi|illinois|il|arizona|az|colorado|co|florida|fl|massachusetts|ma|new york|ny)"
)

_IE_STRONG_RE = re.compile(r"(?<!northern )\b(?:ireland|éire|eire|republic of ireland)\b", re.I)
_REMOTE_RE = re.compile(r"\b(?:remote|fully remote|work from home|wfh|anywhere in ireland|home[- ]based|distributed team|telecommute)\b", re.I)
_HYBRID_RE = re.compile(r"\b(?:hybrid|flexible hybrid|partially remote|remote[- ]friendly|\d\s*days?\s*(?:per week\s*)?(?:in (?:the )?office|on[- ]site)|(?:in|at) (?:the )?office \d\s*days?)\b", re.I)
_ONSITE_RE = re.compile(r"\b(?:on[- ]?site|in[- ]office|in person|office[- ]based)\b", re.I)
_IRELAND_BASED_RE = re.compile(
    r"\b(?:based in ireland|reside in ireland|residing in ireland|living in ireland|located in ireland|"
    r"must be based in (?:ireland|the republic of ireland)|irish[- ]based|within ireland|in ireland|"
    r"right to work in ireland|eligible to work in ireland|ireland[- ]based)\b",
    re.I,
)
_NON_IE_REMOTE_RE = re.compile(
    r"\b(?:remote\s*[\(\-–,]?\s*(?:us|usa|united states|uk|united kingdom|canada|india|emea|europe|germany|poland|spain|france|netherlands|apac|latam)|"
    r"(?:us|usa|uk|canada|india|emea|apac)\s*[\(\-–]?\s*remote)\b",
    re.I,
)


def _find_places(text: str) -> list[str]:
    t = lower_norm(text)
    found = []
    for p in IE_PLACES:
        if re.search(r"(?<![a-z])" + re.escape(p) + r"(?![a-z])", t):
            found.append(p)
    return found


def classify_location(location: str, description: str = "", title: str = "") -> dict[str, Any]:
    loc = norm_space(location)
    desc = description or ""
    reasons: list[str] = []
    evidence: list[str] = []

    # US "Dublin, OH" style trap.
    if re.search(r"\bdublin\s*,\s*" + US_STATE_AFTER_DUBLIN + r"\b", loc, re.I):
        return {"valid": False, "reason": "location_not_ireland",
                "detail": f"Location is Dublin outside Ireland: {loc}", "city": "", "places": [],
                "arrangement": "Onsite", "evidence": []}

    places_loc = _find_places(loc)
    roi_places_loc = [p for p in places_loc if p not in {
        "belfast", "derry", "londonderry", "lisburn", "newry", "armagh", "enniskillen", "omagh", "coleraine"}]
    ni_in_loc = bool(re.search(r"\b(?:northern ireland|belfast|derry|londonderry|lisburn|newry|armagh|enniskillen|omagh|coleraine)\b", loc, re.I))
    ireland_in_loc = bool(_IE_STRONG_RE.search(loc))
    foreign_in_loc = [p for p in NON_ROI_PLACES if re.search(r"(?<![a-z])" + re.escape(p) + r"(?![a-z])", lower_norm(loc))]
    has_irish_signal = bool(ireland_in_loc or roi_places_loc)

    # Pure foreign location without any Irish signal.
    if foreign_in_loc and not has_irish_signal:
        return {"valid": False, "reason": "location_not_ireland",
                "detail": f"Location is outside the Republic of Ireland: {loc}", "city": "",
                "places": [], "arrangement": _arrangement(loc, desc), "evidence": []}

    # Bare "Remote" (no place) or "EMEA" only: require Ireland evidence in the description.
    if not has_irish_signal:
        if re.search(r"\bremote\b", loc, re.I) and not _NON_IE_REMOTE_RE.search(loc):
            if _IRELAND_BASED_RE.search(desc) or re.search(r"\b(?:remote|work from home|wfh)[^.]{0,80}\bireland\b", desc, re.I) or re.search(r"\bireland\b[^.]{0,80}\b(?:remote|work from home|wfh)\b", desc, re.I):
                has_irish_signal = True
                evidence.append("Ireland remote confirmed in description")
                roi_places_loc = []
            else:
                return {"valid": False, "reason": "location_not_ireland",
                        "detail": f"Remote role without Ireland base: {loc or 'no location'}", "city": "",
                        "places": [], "arrangement": "Remote", "evidence": []}
        elif not loc and _IRELAND_BASED_RE.search(desc) and _REMOTE_RE.search(desc):
            has_irish_signal = True
            evidence.append("Ireland base in description")
        elif not loc and re.search(r"\b(?:dublin|cork|galway|limerick|waterford|athlone|sligo|kilkenny)\b", desc, re.I) and len(loc) == 0:
            # Missing location field but description clearly names an Irish city.
            desc_places = [p for p in _find_places(desc) if p not in IE_COUNTIES]
            if desc_places and _IRELAND_BASED_RE.search(desc):
                has_irish_signal = True
                roi_places_loc = desc_places[:2]
                evidence.append("Irish location in description")
            else:
                return {"valid": False, "reason": "location_not_ireland",
                        "detail": f"No Republic of Ireland location: {loc or 'missing'}", "city": "",
                        "places": [], "arrangement": _arrangement(loc, desc), "evidence": []}
        else:
            return {"valid": False, "reason": "location_not_ireland",
                    "detail": f"Not a Republic of Ireland location: {loc or 'missing'}", "city": "",
                    "places": [], "arrangement": _arrangement(loc, desc), "evidence": []}

    # Northern Ireland only.
    if ni_in_loc and not ireland_in_loc and not roi_places_loc and not _IRELAND_BASED_RE.search(desc):
        return {"valid": False, "reason": "location_not_ireland",
                "detail": f"Northern Ireland is outside the Republic of Ireland: {loc}", "city": "",
                "places": [], "arrangement": _arrangement(loc, desc), "evidence": []}

    # If location mixes foreign and Irish (e.g. "Dublin or London"), keep. If only US remote tag, reject.
    if _NON_IE_REMOTE_RE.search(loc) and not roi_places_loc and not ireland_in_loc:
        return {"valid": False, "reason": "location_not_ireland",
                "detail": f"Remote region is not Ireland: {loc}", "city": "",
                "places": [], "arrangement": "Remote", "evidence": []}

    city = ""
    for p in roi_places_loc:
        if p not in IE_COUNTIES:
            city = p
            break
    if not city and roi_places_loc:
        city = roi_places_loc[0]
    if not city and ireland_in_loc:
        city = "Ireland"

    arrangement = _arrangement(loc, desc)
    if arrangement == "Remote":
        evidence.append("Remote work arrangement")
    elif arrangement == "Hybrid":
        evidence.append("Hybrid work arrangement")
    return {
        "valid": True, "reason": "", "detail": "", "city": city.title() if city else "Ireland",
        "places": sorted(set(roi_places_loc)), "arrangement": arrangement, "evidence": evidence,
    }


def _arrangement(loc: str, desc: str) -> str:
    text = f"{loc} {desc[:6000]}"
    if _REMOTE_RE.search(loc) or re.search(r"\b(?:fully remote|100% remote|remote[- ]first|remote position|remote role|work from home|wfh|remote working)\b", desc, re.I):
        # Hybrid wording can also include "remote"; prefer hybrid if explicitly described as hybrid.
        if _HYBRID_RE.search(loc) or re.search(r"\bhybrid\b", desc, re.I):
            return "Hybrid"
        return "Remote"
    if _HYBRID_RE.search(text):
        return "Hybrid"
    if _ONSITE_RE.search(loc):
        return "Onsite"
    return "Onsite"


# ---------------------------------------------------------------------------
# Technology relevance
# ---------------------------------------------------------------------------
NON_TECH_TITLE_RE = re.compile(
    r"\b(?:account executive|account manager|sales development|sales representative|sales associate|"
    r"business development|marketing|seo|content writer|copywriter|social media|brand manager|"
    r"recruiter|talent acquisition|talent partner|human resources|people partner|payroll|"
    r"finance|financial analyst|accountant|accounting|audit|auditor|tax|legal|counsel|paralegal|"
    r"compliance|customer success|customer support|customer care|client support|office manager|"
    r"executive assistant|administrative|admin assistant|receptionist|retail|barista|warehouse|"
    r"driver|nurse|clinician|pharmacist|teacher|lecturer|professor|tutor|"
    r"business analyst|operations associate|operations manager|program manager|project manager|"
    r"product manager|product owner|scrum master|delivery manager|"
    r"risk analyst|credit analyst|investment analyst|fund accountant|"
    r"mechanical engineer|civil engineer|structural engineer|process engineer|chemical engineer|"
    r"manufacturing engineer|validation engineer|quality engineer|quality specialist|"
    r"field service|maintenance technician|lab technician|scientist|research assistant|"
    r"data entry)\b",
    re.I,
)
# Technical exceptions that beat a non-tech title match.
TECH_TITLE_EXCEPTION_RE = re.compile(
    r"\b(?:solutions engineer|sales engineer|technical account manager|salesforce developer|"
    r"technical support|it support|application support|production support|cloud support|"
    r"technical operations|technical program|technical product|technical consultant|"
    r"technical implementation|technical analyst|technical specialist|data analyst|business intelligence|"
    r"security analyst|soc analyst|qa analyst|test analyst|software|developer|machine learning|artificial intelligence|"
    r"data scien|computer vision|\bnlp\b)\b",
    re.I,
)
TITLE_TECH_RE = re.compile(
    r"\b(?:software|developer|programmer|programming|full[- ]?stack|front[- ]?end|back[- ]?end|"
    r"web (?:engineer|developer|designer)|mobile (?:engineer|developer)|"
    r"python|java(?:script)?|typescript|node(?:\.?js)?|react|angular|vue|\.net|c#|c\+\+|golang|\brust\b|\bphp\b|"
    r"spring|django|fastapi|flask|rails|laravel|api(?:s)? engineer|"
    r"devops|devsecops|site reliability|\bsre\b|platform engineer|platform engineering|"
    r"infrastructure|cloud|aws|azure|gcp|kubernetes|docker|terraform|linux|unix|"
    r"sysadmin|system administrator|systems engineer|systems administrator|network engineer|"
    r"network administrator|network operations|security engineer|cyber|information security|\bsoc\b|"
    r"penetration|application security|security analyst|security operations|identity and access|"
    r"\bqa\b|quality assurance|test(?:ing)? engineer|software test|automation (?:test|engineer|tester|developer)|"
    r"test automation|manual tester|qa analyst|qa engineer|"
    r"data engineer|data analyst|data analytics|analytics engineer|business intelligence|\bbi\b|"
    r"database|dba|data warehouse|etl|"
    r"machine learning|\bai\b|artificial intelligence|ml engineer|mlops|generative|\bllm|"
    r"computer vision|\bnlp\b|data scien|deep learning|"
    r"robotics|embedded|firmware|\biot\b|hardware engineer|fpga|asic|"
    r"solutions engineer|forward deployed|technical consultant|technical implement|"
    r"technical support|cloud support|application support|production support|\bit support\b|"
    r"service desk|helpdesk|help desk|technical operations|technical analyst|technical specialist|"
    r"developer tools|developer experience|developer advocate|developer relations|observability|"
    r"reliability engineer|blockchain|web3|smart contract|technical program|technical product|"
    r"computer engineer|integration engineer|implementation engineer|field application engineer|"
    r"technical account manager|technical support engineer|support engineer|"
    r"information technology|ict|computer science|software architect|"
    r"graduate (?:software|data|cloud|devops|ai|security|qa|test|technology|technical|it)|"
    r"technology graduate|technology associate|it graduate|engineering graduate)\b",
    re.I,
)
TECH_DESC_STRONG_RE = re.compile(
    r"\b(?:software|programming|python|java|javascript|typescript|c\+\+|c#|golang|rust|php|"
    r"react|angular|node|django|fastapi|spring|rest api|graphql|microservices|aws|azure|gcp|"
    r"cloud|devops|kubernetes|docker|terraform|ci/cd|linux|sql|postgresql|mysql|mongodb|"
    r"machine learning|artificial intelligence|llm|generative ai|data pipeline|etl|"
    r"cybersecurity|penetration test|siem|soc|qa|selenium|cypress|playwright|automation|"
    r"embedded|firmware|rtos|fpga|networking|tcp/ip|active directory|sysadmin|"
    r"git|agile|api|apis|database|software development|code|coding|debugging|technical support|"
    r"troubleshooting|it support|ticketing system|scripting|powershell|bash)\b",
    re.I,
)

TECH_CATALOG: list[tuple[str, str]] = [
    ("Python", r"\bpython\b"), ("Java", r"\bjava\b(?!script)"), ("JavaScript", r"\bjavascript\b"),
    ("TypeScript", r"\btypescript\b"), ("C++", r"c\+\+"), ("C#", r"c#|c sharp"), ("C", r"(?:c/c\+\+|\bc programming\b|\bin c\b|\bc language\b)"),
    ("Go", r"\bgolang\b|\bgo language\b"), ("Rust", r"\brust\b"), ("PHP", r"\bphp\b"),
    ("Kotlin", r"\bkotlin\b"), ("Swift", r"\bswift\b"), ("Scala", r"\bscala\b"), ("Ruby", r"\bruby\b"),
    (".NET", r"\.net\b|dotnet"), ("React", r"\breact(?:\.js|js)?\b"), ("Angular", r"\bangular\b"),
    ("Vue", r"\bvue(?:\.js|js)?\b"), ("Node.js", r"\bnode(?:\.js|js)?\b"), ("Django", r"\bdjango\b"),
    ("FastAPI", r"\bfastapi\b"), ("Flask", r"\bflask\b"), ("Spring", r"\bspring (?:boot|framework|cloud)\b|\bspring\b"),
    ("REST APIs", r"\brest(?:ful)? apis?\b"), ("GraphQL", r"\bgraphql\b"), ("gRPC", r"\bgrpc\b"),
    ("Microservices", r"\bmicroservices?\b"), ("Kafka", r"\bkafka\b"), ("RabbitMQ", r"\brabbitmq\b"),
    ("Redis", r"\bredis\b"), ("PostgreSQL", r"\bpostgres(?:ql)?\b"), ("MySQL", r"\bmysql\b"),
    ("SQL", r"\bsql\b"), ("NoSQL", r"\bnosql\b"), ("MongoDB", r"\bmongodb\b"), ("Snowflake", r"\bsnowflake\b"),
    ("Databricks", r"\bdatabricks\b"), ("dbt", r"\bdbt\b"), ("Airflow", r"\bairflow\b"), ("Spark", r"\bspark\b"),
    ("AWS", r"\baws\b|amazon web services"), ("Azure", r"\bazure\b"), ("GCP", r"\b(?:gcp|google cloud)\b"),
    ("Kubernetes", r"\bkubernetes\b|\bk8s\b"), ("Docker", r"\bdocker\b"), ("Terraform", r"\bterraform\b"),
    ("CI/CD", r"\bci/cd\b|\bcontinuous integration\b|\bcontinuous delivery\b"), ("Ansible", r"\bansible\b"),
    ("Jenkins", r"\bjenkins\b"), ("GitHub Actions", r"github actions"), ("Git", r"\bgit\b"),
    ("Linux", r"\blinux\b"), ("Unix", r"\bunix\b"), ("Windows Server", r"windows server"),
    ("Active Directory", r"active directory"), ("PowerShell", r"powershell"), ("Bash", r"\bbash\b"),
    ("Networking", r"\b(?:tcp/ip|dns|vpn|routing|switching|firewall|network engineering|computer networking)\b"),
    ("DevOps", r"\bdevops\b"), ("SRE", r"\bsite reliability\b|\bsre\b"), ("Platform Engineering", r"\bplatform engineering\b"),
    ("Observability", r"\bobservability\b|\bmonitoring\b"), ("Datadog", r"\bdatadog\b"), ("Grafana", r"\bgrafana\b"),
    ("Machine Learning", r"\bmachine learning\b|\bml\b"), ("AI", r"\bartificial intelligence\b|\b(?:ai|genai)\b"),
    ("Generative AI", r"\bgenerative ai\b|\bgenai\b"), ("LLMs", r"\bllms?\b|\blarge language models?\b"),
    ("MLOps", r"\bmlops\b"), ("PyTorch", r"\bpytorch\b"), ("TensorFlow", r"\btensorflow\b"),
    ("NLP", r"\bnlp\b|\bnatural language processing\b"), ("Computer Vision", r"\bcomputer vision\b"),
    ("Data Engineering", r"\bdata engineer(?:ing)?\b|\bdata pipelines?\b|\betl\b"),
    ("Data Analytics", r"\bdata analytics\b|\bdata analysis\b"), ("Power BI", r"\bpower bi\b"),
    ("Tableau", r"\btableau\b"), ("Looker", r"\blooker\b"), ("Business Intelligence", r"\bbusiness intelligence\b"),
    ("Cybersecurity", r"\bcybersecurity\b|\bcyber security\b|\binformation security\b"),
    ("SOC", r"\bsoc\b|\bsecurity operations\b"), ("SIEM", r"\bsiem\b"), ("Penetration Testing", r"\bpenetration test"),
    ("IAM", r"\bidentity and access\b|\biam\b"), ("QA", r"\bqa\b|\bquality assurance\b"),
    ("Selenium", r"\bselenium\b"), ("Cypress", r"\bcypress\b"), ("Playwright", r"\bplaywright\b"),
    ("Test Automation", r"\btest automation\b|\bautomation testing\b|\bautomated testing\b"),
    ("Embedded", r"\bembedded\b"), ("Firmware", r"\bfirmware\b"), ("RTOS", r"\brtos\b"),
    ("IoT", r"\biot\b|\binternet of things\b"), ("FPGA", r"\bfpga\b"), ("ASIC", r"\basic\b"),
    ("Robotics", r"\brobotics\b"), ("Blockchain", r"\bblockchain\b|\bweb3\b|\bsmart contracts?\b"),
    ("Kubernetes", r"\bkubernetes\b"), ("Technical Support", r"\b(?:technical|application|production|cloud|it) support\b"),
    ("Solutions Engineering", r"\bsolutions? engineer(?:ing)?\b|\bforward deployed\b"),
    ("Agile", r"\bagile\b|\bscrum\b"), ("Jira", r"\bjira\b"), ("Confluence", r"\bconfluence\b"),
    ("Salesforce", r"\bsalesforce\b"), ("ServiceNow", r"\bservicenow\b"), ("SAP", r"\bsap\b"),
    ("Terraform", r"\bterraform\b"), ("HashiCorp", r"\bhashicorp\b"), ("OpenShift", r"\bopenshift\b"),
]

_SENIOR_TITLE_RE = re.compile(
    r"\b(?:senior|sr\.?|lead|principal|staff|manager|head|director|vp|vice president|chief|"
    r"mid[- ]level|experienced|expert|engineer\s*(?:ii|iii|iv|2|3|4)\b|"
    r"developer\s*(?:ii|iii|iv|2|3|4)\b|analyst\s*(?:ii|iii|2|3)\b|"
    r"sde\s*(?:ii|iii|2|3)\b|level\s*[2345]\b|distinguished|fellow)\b",
    re.I,
)
_ENTRY_TITLE_RE = re.compile(
    r"\b(?:graduate|new grad(?:uate)?|grad\b|intern(?:ship)?|placement|trainee|apprentice|"
    r"junior|jr\.?|entry[- ]level|early career|emerging talent|university graduate|recent graduate|"
    r"final[- ]year|engineer\s*(?:i|1|one)\b|developer\s*(?:i|1|one)\b|analyst\s*(?:i|1|one)\b|"
    r"associate\s+(?:software|data|engineer|developer|ai|cloud|devops|security|qa|test|technical|it|solutions|applications?|technology|digital|systems?)|"
    r"associate (?:professional|consultant|technologist)|software engineering associate|technology associate|"
    r"it associate|support associate|application support associate|graduate programme|graduate program|"
    r"student placement|summer intern|summer analyst|spring insight|industrial placement)\b",
    re.I,
)
_ENTRY_DESC_STRONG_RE = re.compile(
    r"\b(?:recent graduate|new grad(?:uate)?|university graduate|graduate (?:programme|program|role|position|"
    r"scheme|opportunity|career|developer|engineer|software|data|analyst|trainee)|"
    r"final[- ]year|penultimate year|graduating (?:in|by) (?:20\d\d|summer 20\d\d|spring 20\d\d|winter 20\d\d)|"
    r"class of 20\d\d|early[- ]career|entry[- ]level|"
    r"no (?:prior |previous |professional )?(?:work |industry )?experience (?:is )?(?:required|needed|necessary|expected)|"
    r"experience (?:is )?not (?:required|necessary)|0\s*(?:-|to|–)\s*1\s*years?|0\s*(?:-|to|–)\s*12\s*months|"
    r"0\s*(?:-|to|–)\s*2\s*years?|graduate[- ]friendly|graduate friendly|"
    r"students? (?:in their )?final year|placement year|internship|trainee|"
    r"emerging talent|graduate development programme|graduate rotation)\b",
    re.I,
)
_GRAD_TARGET_RE = re.compile(
    r"\b(?:graduate|new grad(?:uate)?|university graduate|recent graduate|final[- ]year|"
    r"early[- ]career|early career|graduate programme|graduate program|graduate scheme|"
    r"class of 20\d\d|students? (?:in their )?final year|placement year|emerging talent)\b",
    re.I,
)


def extract_technologies(text: str) -> list[str]:
    found: list[str] = []
    for name, pat in TECH_CATALOG:
        if re.search(pat, text or "", re.I) and name not in found:
            found.append(name)
    return found


def classify_tech(title: str, description: str = "") -> dict[str, Any]:
    title = norm_space(title)
    text = f"{title}\n{description or ''}"
    nontech = NON_TECH_TITLE_RE.search(title)
    exception = TECH_TITLE_EXCEPTION_RE.search(title)
    title_tech = bool(TITLE_TECH_RE.search(title))
    # "Product Manager" only technical with a technical qualifier.
    if nontech and not exception:
        return {
            "is_tech": False, "relevance": 0.0, "technologies": extract_technologies(text),
            "title_tech": False, "nontech_title": True,
            "reason": f"Non-technical title: matched '{nontech.group(0)}'",
        }
    # Generic "scientist" is excluded unless title has AI/ML/data/computer.
    if title_tech or exception:
        tech_hits = extract_technologies(text)
        rel = min(1.0, 0.78 + 0.025 * min(len(tech_hits), 8))
        if re.search(r"\b(?:software|developer|engineer|data|cloud|devops|security|devops)\b", title, re.I):
            rel = min(1.0, rel + 0.04)
        return {
            "is_tech": True, "relevance": round(rel, 2), "technologies": tech_hits,
            "title_tech": True, "nontech_title": False, "reason": "Technical title",
        }
    # Ambiguous or generic title: description must be clearly technical.
    tech_hits = extract_technologies(description or "")
    strong_desc_hits = len(set(m.group(0).lower() for m in TECH_DESC_STRONG_RE.finditer(description or "")))
    if len(tech_hits) >= 2 and strong_desc_hits >= 2 and not nontech:
        rel = min(0.8, 0.5 + 0.03 * len(tech_hits))
        return {
            "is_tech": True, "relevance": round(rel, 2), "technologies": tech_hits,
            "title_tech": False, "nontech_title": False,
            "reason": "Generic title, technical description",
        }
    return {
        "is_tech": False, "relevance": 0.0, "technologies": tech_hits,
        "title_tech": False, "nontech_title": False,
        "reason": "No clear technology role signal in title or description",
    }


# ---------------------------------------------------------------------------
# Experience
# ---------------------------------------------------------------------------
_YEAR_RANGE_RE = re.compile(r"(\d{1,2})\s*(?:-|–|to)\s*(\d{1,2})\s*(?:\+)?\s*years?", re.I)
_YEAR_PLUS_RE = re.compile(r"(?:at least|minimum(?: of)?|min\.?|requires?|required|need(?:ed)?|must have)?\s*(?:a\s+)?(\d{1,2})\s*\+\s*years?", re.I)
_YEAR_EXP_RE = re.compile(
    r"(?:at least|minimum(?: of)?|min\.?|requires?|required|need(?:ed)?|must have|with)?\s*(?:a\s+)?"
    r"(\d{1,2})\s*(?:(?:-|–|to)\s*(\d{1,2})\s*)?(?:years?|yrs?)\s+(?:of\s+)?"
    r"(?:[a-z][a-z-]*\s+){0,4}experience",
    re.I,
)
_WORD_NUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
_WORD_YEAR_RANGE_RE = re.compile(r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\s*(?:-|–|to)\s*(one|two|three|four|five|six|seven|eight|nine|ten)\s*years?\b", re.I)
_WORD_YEAR_RE = re.compile(r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\s*(?:\+)?\s*(?:years?|yrs?)\b", re.I)
_MONTHS_RE = re.compile(r"(\d{1,2})\s*(?:-|–|to)\s*(\d{1,2})\s*months?", re.I)


def _extract_years(text: str) -> tuple[int | None, int | None, str]:
    """Return (min_years, max_years, evidence) from text. Conservative: takes the largest lower bound."""
    t = text or ""
    mins: list[int] = []
    maxs: list[int] = []
    ev = ""
    for m in _YEAR_RANGE_RE.finditer(t):
        a, b = int(m.group(1)), int(m.group(2))
        mins.append(a); maxs.append(b)
        ev = ev or norm_space(t[max(0, m.start() - 50): m.end() + 50])
    for m in _YEAR_PLUS_RE.finditer(t):
        a = int(m.group(1))
        mins.append(a)
        ev = ev or norm_space(t[max(0, m.start() - 50): m.end() + 50])
    for m in _YEAR_EXP_RE.finditer(t):
        a = int(m.group(1)); b = int(m.group(2)) if m.group(2) else None
        mins.append(a)
        if b is not None:
            maxs.append(b)
        else:
            maxs.append(a)
        ev = ev or norm_space(t[max(0, m.start() - 50): m.end() + 50])
    for m in _MONTHS_RE.finditer(t):
        a, b = int(m.group(1)), int(m.group(2))
        if b <= 24:
            mins.append(0); maxs.append(1)
            ev = ev or norm_space(t[max(0, m.start() - 40): m.end() + 40])
    for m in _WORD_YEAR_RANGE_RE.finditer(t):
        a, b = _WORD_NUM[m.group(1).lower()], _WORD_NUM[m.group(2).lower()]
        mins.append(a); maxs.append(b)
        ev = ev or norm_space(t[max(0, m.start() - 50): m.end() + 50])
    for m in _WORD_YEAR_RE.finditer(t):
        a = _WORD_NUM[m.group(1).lower()]
        mins.append(a); maxs.append(a)
        ev = ev or norm_space(t[max(0, m.start() - 50): m.end() + 50])
    if not mins:
        return None, None, ""
    return max(mins), max(maxs) if maxs else None, ev


def _grad_eligibility_notes(text: str) -> list[str]:
    notes: list[str] = []
    t = text or ""
    for m in re.finditer(r"graduat(?:e|ing)\s+(?:by|in|before)\s+(?:(summer|spring|fall|autumn|winter)\s+)?(20\d\d)", t, re.I):
        season = (m.group(1) or "").lower(); year = int(m.group(2))
        if year < 2026 or (year == 2026 and season in ("summer", "spring", "winter", "fall", "autumn")):
            notes.append(f"Graduation window may exclude Pre (graduated Dec 2026): '{m.group(0)}'")
        elif "by" not in m.group(0).lower() and year >= 2027:
            notes.append(f"Targets graduates in {year}: '{m.group(0)}' - confirm whether Dec 2026 graduates are accepted")
    for m in re.finditer(r"class of (20\d\d)", t, re.I):
        year = int(m.group(1))
        if year >= 2027:
            notes.append(f"Targets class of {year}: confirm whether Dec 2026 graduates are accepted")
    for m in re.finditer(r"(20\d\d)\s+graduates?", t, re.I):
        year = int(m.group(1))
        if year >= 2027 and f"{year}" not in " ".join(notes):
            notes.append(f"Targets {year} graduates: confirm whether Dec 2026 graduates are accepted")
    # De-duplicate while keeping order.
    seen = set(); out = []
    for n in notes:
        if n not in seen:
            seen.add(n); out.append(n)
    return out[:4]


def classify_experience(title: str, description: str = "") -> dict[str, Any]:
    title = norm_space(title)
    desc = description or ""
    reasons: list[str] = []
    senior_match = _SENIOR_TITLE_RE.search(title)
    senior_title = bool(senior_match)
    if senior_title and senior_match and senior_match.group(0).lower() == "manager":
        if re.search(r"\btechnical (?:product|program|project) manager\b|\b(?:platform|api|developer|cloud|data|ai|security|infrastructure|technical) product manager\b", title, re.I):
            senior_title = False
    entry_title = bool(_ENTRY_TITLE_RE.search(title))
    title_grad = bool(re.search(r"\b(?:graduate|new grad(?:uate)?|intern(?:ship)?|placement|trainee|apprentice)\b", title, re.I))
    grad_target = bool(title_grad or _GRAD_TARGET_RE.search(desc[:9000]))
    entry_desc = bool(_ENTRY_DESC_STRONG_RE.search(desc[:12000]))
    min_y, max_y, year_ev = _extract_years(desc[:16000])
    is_intern = bool(re.search(r"\b(?:intern|internship|placement|summer analyst|industrial placement|spring insight)\b", title, re.I) or re.search(r"\b(?:internship|placement year|summer internship|12[- ]month placement|6[- ]month placement)\b", desc[:12000], re.I))
    is_graduate = bool(re.search(r"\b(?:graduate|new grad(?:uate)?|university graduate|recent graduate|grad programme|grad program|graduate programme|graduate program|graduate scheme)\b", f"{title}\n{desc[:9000]}", re.I))
    notes = _grad_eligibility_notes(desc[:16000])
    base = {
        "min_years": min_y, "max_years": max_y, "year_evidence": truncate(year_ev, 220),
        "is_intern": is_intern, "is_graduate": is_graduate, "graduate_targeted": grad_target,
        "senior_title": senior_title, "eligibility_notes": notes,
        "exact_entry": False,
    }

    if senior_title:
        return {**base, "entry_level": False, "eligible": False, "graduate_friendly": False,
                "experience_requirement": "Senior or 2+ years (title)",
                "reasons": [f"Senior/experienced title: '{_SENIOR_TITLE_RE.search(title).group(0)}'"],
                "exact_entry": False}

    def keep(level, req, friendly=False, exact=False, why=None):
        return {**base, "entry_level": level, "eligible": True, "graduate_friendly": friendly,
                "experience_requirement": req, "reasons": why or reasons, "exact_entry": exact}

    def reject(req, why):
        return {**base, "entry_level": False, "eligible": False, "graduate_friendly": False,
                "experience_requirement": req, "reasons": why, "exact_entry": False}

    # Explicit years in the description are the strongest signal.
    if min_y is not None:
        if min_y >= 2:
            return reject(f"{min_y}+ years", [f"Description requires {min_y}+ years: '{truncate(year_ev, 140)}'"])
        if min_y == 1:
            # "0-1" has min 0; min 1 means 1-2, "1+", or "1 year".
            if grad_target and (max_y is None or max_y <= 2):
                return keep(True, f"1-{max_y or '2'} years (graduate or early-career targeted)", friendly=True,
                            why=[f"Requires {min_y}-{max_y or '2'} years but targets graduates/early career: '{truncate(year_ev, 140)}'"])
            return reject(f"{min_y}-{max_y or '+'} years", [f"Requires {min_y}+ years and is not graduate targeted: '{truncate(year_ev, 140)}'"])
        # min_y == 0
        if max_y is not None and max_y <= 1:
            return keep(True, "0-1 years", friendly=True, exact=True,
                        why=[f"Explicit 0-1 year requirement: '{truncate(year_ev, 140)}'"])
        if max_y == 2:
            if grad_target or entry_title:
                return keep(True, "0-2 years (entry or graduate targeted)", friendly=True, exact=True,
                            why=[f"Explicit 0-2 year requirement with entry target: '{truncate(year_ev, 140)}'"])
            return keep("unclear", "0-2 years (entry unclear)", why=[f"0-2 year requirement without graduate wording: '{truncate(year_ev, 140)}'"])
        if max_y is None:
            return keep(True, "0 years+ (no experience required)", friendly=True, exact=True,
                        why=[f"Explicit zero years requirement: '{truncate(year_ev, 140)}'"])

    # No explicit years.
    if entry_title:
        req = "Graduate / intern / junior" if title_grad else "Entry level / associate"
        return keep(True, req, friendly=True, exact=True,
                    why=[f"Entry-level title: '{_ENTRY_TITLE_RE.search(title).group(0)}'", "No 2+ year requirement stated"])
    if entry_desc:
        m = _ENTRY_DESC_STRONG_RE.search(desc[:12000])
        return keep(True, "Graduate or entry level (description)", friendly=bool(grad_target), exact=bool(grad_target),
                    why=[f"Description targets early career: '{truncate(m.group(0), 100)}'", "No 2+ year requirement stated"])
    return keep("unclear", "Not stated", friendly=False,
                why=["No years of experience stated and no entry-level marker"])


# ---------------------------------------------------------------------------
# Sponsorship and work authorisation
# ---------------------------------------------------------------------------
_NO_SPONSOR_RE = re.compile(
    r"\b(?:no|not|unable to|cannot|can't|do not|don't|does not|doesn't|will not|won't)\s+"
    r"(?:be\s+)?(?:offer(?:ing)?\s+|provide\s+|support\s+|sponsor\s+)?(?:visa\s+|employment\s+|work\s+)?"
    r"sponsor(?:ship|ing|ed)?\b|"
    r"\bsponsorship\s+(?:is\s+)?(?:not|unavailable|isn't)\b|"
    r"\bwithout (?:visa |employment |work )?sponsorship\b|"
    r"\b(?:visa|employment|work permit)\s+sponsorship\s+(?:is\s+)?(?:not|unavailable)\b",
    re.I,
)
_EXPLICIT_SPONSOR_RE = re.compile(
    r"\b(?:we|the company|company|employer)?\s*(?:will|can|do|does|are able to|is able to|happy to|willing to)\s+"
    r"(?:offer|provide|support|sponsor)\s+(?:visa\s+|employment\s+|work\s+|permit\s+)?(?:sponsorship|sponsor(?:ing)?)\b|"
    r"\b(?:visa|employment permit|work permit)\s+sponsorship\s+(?:is\s+)?(?:available|offered|provided|supported|possible)\b|"
    r"\bsponsorship\s+(?:is\s+)?(?:available|offered|provided|supported)\b|"
    r"\bwe sponsor\b|\bsponsorship provided\b|\bvisa sponsorship\b|"
    r"\bcritical skills employment permit\b|\bemployment permit support\b|"
    r"\b(?:visa|immigration|relocation)\s+(?:and|&)\s+(?:relocation|visa|immigration)\s+(?:support|assistance)\b|"
    r"\brelocation (?:and|&) visa (?:support|assistance)\b",
    re.I,
)
_EXISTING_AUTH_RE = re.compile(
    r"\b(?:must|should|need to|required to)\s+(?:already\s+)?(?:have|hold|possess)\s+(?:the\s+)?"
    r"(?:right to work|work authorisation|work authorization|work permit|existing right to work)\b|"
    r"\bexisting (?:right to work|work authorisation|work authorization|work permit)\b|"
    r"\balready (?:have|hold)\s+(?:the\s+)?right to work\b|"
    r"\beligible to work in (?:ireland|the eu|eea)\s*(?:without|unrestricted|independently)?\b|"
    r"\bstamp 1g\b|\bstamp 4\b|\bunrestricted right to work\b|"
    r"\bmust have (?:a )?valid (?:irish |eu |eea )?(?:work permit|visa)\b|"
    r"\bno (?:visa )?sponsorship (?:is )?(?:available|offered|provided)\b",
    re.I,
)
_CRITICAL_SKILLS_ROLES = [
    "software", "programming", "developer", "web", "cloud", "devops", "platform", "data",
    "ai", "machine learning", "cyber", "security", "network", "embedded", "firmware", "qa",
    "test", "site reliability", "database", "systems", "computer",
]


def _sentence_around(text: str, start: int, end: int, width: int = 180) -> str:
    left = max(0, start - width)
    right = min(len(text), end + width)
    return truncate(text[left:right].replace("\n", " "), 320)


def classify_sponsorship(text: str) -> dict[str, Any]:
    t = text or ""
    no_m = _NO_SPONSOR_RE.search(t)
    yes_m = _EXPLICIT_SPONSOR_RE.search(t)
    auth_m = _EXISTING_AUTH_RE.search(t)
    evidence: list[str] = []
    if no_m:
        evidence.append(_sentence_around(t, no_m.start(), no_m.end()))
        return {
            "sponsorship": "No sponsorship",
            "work_authorisation": "Employer states it does not sponsor, or requires existing right to work: " + truncate(evidence[0], 220),
            "sponsorship_evidence": evidence,
        }
    if yes_m:
        evidence.append(_sentence_around(t, yes_m.start(), yes_m.end()))
        # Explicit sponsor phrase may be negated nearby ("not available"); double check.
        snippet_l = evidence[0].lower()
        if re.search(r"\b(?:not|no|unable|cannot|can't)\b[^.]{0,20}sponsor", snippet_l):
            return {
                "sponsorship": "No sponsorship",
                "work_authorisation": "Employer states no sponsorship: " + truncate(evidence[0], 220),
                "sponsorship_evidence": evidence,
            }
        return {
            "sponsorship": "Explicitly sponsors",
            "work_authorisation": "Employer states visa or employment permit sponsorship is available: " + truncate(evidence[0], 220),
            "sponsorship_evidence": evidence,
        }
    if auth_m:
        evidence.append(_sentence_around(t, auth_m.start(), auth_m.end()))
        return {
            "sponsorship": "Requires existing work authorisation",
            "work_authorisation": "Requires existing work authorisation (no sponsorship stated): " + truncate(evidence[0], 220),
            "sponsorship_evidence": evidence,
        }
    return {
        "sponsorship": "Sponsorship possible or unclear",
        "work_authorisation": "Not stated in the posting. Ireland's Critical Skills Employment Permit list covers many software, cloud, data, AI and security roles, but sponsorship is not confirmed for this employer.",
        "sponsorship_evidence": [],
    }


# ---------------------------------------------------------------------------
# Job type and salary
# ---------------------------------------------------------------------------
def classify_job_type(title: str, description: str = "", employment_type_hint: str = "") -> str:
    t = lower_norm(f"{title}\n{employment_type_hint}")
    d = lower_norm(description or "")
    if re.search(r"\b(?:intern|internship|placement|summer analyst|industrial placement|spring insight)\b", t):
        return "Internship"
    if employment_type_hint and re.search(r"\bintern\b", employment_type_hint, re.I):
        return "Internship"
    if re.search(r"\b(?:graduate programme|graduate program|graduate scheme|graduate development|grad programme|trainee programme|trainee program|graduate rotation)\b", t + "\n" + d[:4000]):
        return "Graduate programme"
    if re.search(r"\bgraduate\b", t) and not re.search(r"\b(?:senior|experienced)\b", t):
        return "Graduate role"
    if re.search(r"\b(?:part[- ]time)\b", t) or (re.search(r"\bpart[- ]time\b", d[:3000]) and not re.search(r"\bfull[- ]time\b", d[:3000])):
        return "Part-time"
    if re.search(r"\b(?:contract|contractor|fixed[- ]term|12[- ]month contract|6[- ]month contract)\b", t) or re.search(r"\b(?:fixed[- ]term contract|specified purpose contract)\b", d[:4000]):
        return "Contract"
    if re.search(r"\bfull[- ]time\b", t + "\n" + d[:3000]):
        return "Full-time"
    return "Full-time (assumed)"


def extract_salary(text: str) -> str | None:
    t = (text or "").replace("\u2013", "-").replace("\u2014", "-")
    amt = r"(?:\d{2,3},\d{3}|\d{4,}|\d{2,3}k)"
    pats = [
        rf"(?:€|EUR\s?)\s?{amt}(?:\s?(?:-|to)\s?(?:€|EUR\s?)?\s?{amt})?(?:\s*(?:per annum|per year|p\.?a\.?|/year|/yr|annually|a year))?",
        rf"(?:£|GBP\s?)\s?{amt}(?:\s?(?:-|to)\s?(?:£|GBP\s?)?\s?{amt})?(?:\s*(?:per annum|per year|p\.?a\.?|/year|/yr|annually|a year))?",
        rf"(?:\$|USD\s?)\s?{amt}(?:\s?(?:-|to)\s?(?:\$|USD\s?)?\s?{amt})?(?:\s*(?:per annum|per year|p\.?a\.?|/year|/yr|annually|a year))?",
    ]
    for pat in pats:
        m = re.search(pat, t, re.I)
        if m:
            val = norm_space(m.group(0))
            # Avoid hourly rates or single tiny numbers that are not salaries.
            if re.search(r"€|EUR|£|GBP|\$|USD", val) and len(val) >= 4:
                return val
    return None
