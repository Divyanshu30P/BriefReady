import re

VAGUE = {
 "modern": "What visual style, references, or design principles define “modern”?",
 "simple": "Which parts should be simple, and what should users be able to do?",
 "user-friendly": "Who are the users, and what tasks should feel easy?",
 "quickly": "What is the exact deadline or target delivery date?",
 "asap": "What is the required delivery date?",
 "soon": "What date should the work be completed by?",
 "attractive": "Can you share examples or a preferred visual direction?",
 "scalable": "What usage volume or growth should the solution support?",
 "secure": "Which security, privacy, or compliance requirements apply?",
 "high quality": "What measurable acceptance criteria define quality?",
 "responsive": "Which screen sizes and devices must be supported?",
 "intuitive": "What user journeys should be straightforward?",
 "professional": "What tone, brand guidelines, or visual references should be followed?"
}
def sentences(text):
    return [x.strip(" \t-•") for x in re.split(r"(?<=[.!?])\s+|\n+", text.strip()) if x.strip(" \t-•")]
def analyze_request(text):
    parts = sentences(text)
    low = text.lower()
    vague = []
    for term, question in VAGUE.items():
        if re.search(r"\b" + re.escape(term) + r"\b", low):
            source = next((s for s in parts if re.search(r"\b" + re.escape(term) + r"\b", s, re.I)), term)
            vague.append({"term":term, "source":source, "question":question})
    vague_sources = {x["source"] for x in vague}
    confirmed, unclear = [], []
    for s in parts:
        if s in vague_sources:
            unclear.append({"text":s, "reason":"Contains wording that needs a measurable definition."})
        elif len(s.split()) >= 4:
            confirmed.append({"text":s, "source":s})
    patterns = {
      "platform":r"\b(website|web app|mobile app|android|ios|dashboard|landing page|e-commerce)\b",
      "audience":r"\b(for|targeting)\s+(small businesses|students|customers|clients|freelancers|users|teams|businesses|teachers|patients)\b",
      "deadline":r"\b(by|before|on)\s+\w+(?:\s+\w+){0,2}\b|\b\d{4}-\d{2}-\d{2}\b",
      "budget":r"(?:budget|cost|price|₹|rs\.?|inr|\$)\s*[:\-]?\s*\d[\d,]*"
    }
    found = {k:re.findall(p, text, re.I) for k,p in patterns.items()}
    found = {k:v for k,v in found.items() if v}
    missing = []
    checks = [
      ("platform","Platform","What platform should be delivered (website, mobile app, or something else)?"),
      ("audience","Target users","Who is the primary target audience?"),
      ("scope","Scope and features","Which pages, features, or user actions are in scope?"),
      ("deadline","Deadline","What is the target delivery date, and are there interim milestones?"),
      ("content","Content ownership","Who will provide the text, images, logo, and other content?"),
      ("done","Definition of done","What will the client use to decide the work is complete and acceptable?")
    ]
    for key, topic, q in checks:
        present = (key in found if key in ("platform","audience","deadline") else
                   bool(re.search(r"\b(page|pages|feature|features|functionality|module|section|login|search|payment|booking|dashboard)\b",low)) if key=="scope" else
                   bool(re.search(r"\b(content|copy|text|images|photos|logo|provided|supply)\b",low)) if key=="content" else
                   bool(re.search(r"\b(approve|approval|acceptance|done when|success criteria|completed when)\b",low)))
        if not present: missing.append({"topic":topic,"question":q})
    questions = [{"priority":"High","topic":f"Clarify “{v['term']}”","question":v["question"],"source":v["source"]} for v in vague]
    questions += [{"priority":"Medium","topic":m["topic"],"question":m["question"],"source":None} for m in missing]
    if not confirmed and not unclear:
        unclear.append({"text":text.strip(),"reason":"The request is too broad to identify testable requirements yet."})
    brief = ["# Project brief","","## Original request",text.strip(),"","## Confirmed information"]
    brief += [f"- {x['text']}" for x in confirmed] or ["- To be confirmed"]
    brief += ["","## Unclear information"] + [f"- {x['text']} — {x['reason']}" for x in unclear]
    brief += ["","## Missing decisions"] + [f"- {m['topic']}: {m['question']}" for m in missing]
    brief += ["","## Acceptance criteria","- To be confirmed with the client."]
    checklist = [
      {"label":"Platform identified","status":"Mentioned" if "platform" in found else "To confirm"},
      {"label":"Target users identified","status":"Mentioned" if "audience" in found else "To confirm"},
      {"label":"Scope and features described","status":"Mentioned" if any(k in low for k in ["page","feature","functionality","module","section"]) else "To confirm"},
      {"label":"Deadline specified","status":"Mentioned" if "deadline" in found else "To confirm"},
      {"label":"Content ownership clarified","status":"Mentioned" if any(k in low for k in ["content","copy","text","images","logo"]) else "To confirm"},
      {"label":"Definition of done agreed","status":"Mentioned" if any(k in low for k in ["acceptance","success criteria","done when"]) else "To confirm"}
    ]
    return {"confirmed":confirmed,"unclear":unclear,"missing":missing,"vague_terms":vague,
      "questions":questions,"checklist":checklist,"brief_markdown":"\n".join(brief),
      "summary":{"confirmed_count":len(confirmed),"unclear_count":len(unclear),
                 "missing_count":len(missing),"vague_count":len(vague)},
      "notice":"First-pass rule-based analysis. Review every result with a human before agreeing on project scope."}
