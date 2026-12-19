"""Generate public-only SacramentoOS dashboard SVGs, using GitHub APIs."""
import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

USER = "RomuloGS-47"
ROOT = Path(__file__).resolve().parents[1]
GQL = """query($login:String!){
 user(login:$login){
  followers{totalCount}
  contributionsCollection{
    contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}
  }
 }
}"""
CSS = """text{font-family:ui-monospace,Consolas,monospace;fill:#edf0e8}
.gold{fill:#e5c17d}.muted{fill:#a1ada7}.green{fill:#75e7aa}
.runner{animation:run 8s linear infinite;transform-origin:0 0}
@keyframes run{0%{transform:translateX(0px)}100%{transform:translateX(928px)}}
@media(prefers-reduced-motion:reduce){.runner{animation:none}}"""
def request(url, payload=None, token=None):
    headers = {"User-Agent": "SacramentoOS-profile", "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if payload is not None:
        headers["Content-Type"] = "application/json"
    req = Request(url, data=None if payload is None else json.dumps(payload).encode(), headers=headers)
    with urlopen(req, timeout=35) as response:
        return json.load(response)

def collect(token):
    if not token:
        raise ValueError("GITHUB_TOKEN is required")
    data = request("https://api.github.com/graphql", {"query": GQL,"variables":{"login":USER}}, token)
    if data.get("errors") or not data.get("data", {}).get("user"):
        raise RuntimeError("GitHub GraphQL did not return the requested calendar; preserving existing SVGs")
    user = data["data"]["user"]
    calendar = user["contributionsCollection"]["contributionCalendar"]
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
    repos = []
    for page in range(1, 101):
        result = request(f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}")
        if not isinstance(result, list):
            raise ValueError("Invalid public repository response")
        repos.extend(r for r in result if not r["private"] and r["owner"]["login"].lower() == USER.lower())
        if len(result) < 100:
            break
    else:
        raise ValueError("Repository pagination limit reached")
    return {"days": days, "total":calendar["totalContributions"],
            "repos":len(repos), "stars":sum(r["stargazers_count"] for r in repos),
            "followers":user["followers"]["totalCount"]}

def validate(data):
    days = data["days"]
    dates = [dt.date.fromisoformat(d["date"]) for d in days]
    counts = [d["contributionCount"] for d in days]
    if not 1 <= len(days) <= 371 or dates != sorted(set(dates)):
        raise ValueError(f"Invalid calendar: {len(days)} dates, expected 1–371 unique sorted dates")
    if any(b-a != dt.timedelta(days=1) for a,b in zip(dates, dates[1:])):
        raise ValueError(f"Missing calendar days: received {len(days)} dates from {dates[0]} to {dates[-1]}")
    if any(type(n) is not int or n < 0 for n in counts):
        raise ValueError("Invalid daily contribution counts")
    for key in ("total","repos","stars","followers"):
        if type(data[key]) is not int or data[key] < 0:
            raise ValueError("Invalid "+key)
    if sum(counts) != data["total"]:
        raise ValueError("Calendar total does not match daily counts")
    return dates, counts

def streaks(counts):
    best = run = 0
    for n in counts:
        run = run + 1 if n else 0
        best = max(best, run)
    # A day still in progress should not reset yesterday's streak.
    end = len(counts) - (not counts[-1])
    current = 0
    for n in reversed(counts[:end]):
        if not n: break
        current += 1
    return current, best

def svg_start(title, h):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{h}" viewBox="0 0 1100 {h}" role="img"><title>{escape(title)}</title><style>{CSS}</style><rect x="1" y="1" width="1098" height="{h-2}" rx="16" fill="#101519" stroke="#b99352" stroke-width="2"/><path d="M24 56H1076" stroke="#50452f"/><circle cx="29" cy="28" r="5" fill="#e5c17d"/><circle cx="45" cy="28" r="5" fill="#707e77"/><circle cx="61" cy="28" r="5" fill="#75e7aa"/>'

def text(x,y,s,size=15,cls="", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}" {extra}>{escape(str(s))}</text>'

def rect(x,y,w,h,fill="#192226",stroke="#394b42",rx=8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'

def render(data):
    dates, counts = validate(data)
    current,best = streaks(counts)
    active = sum(n>0 for n in counts)
    stamp = dates[-1].isoformat()
    a = [svg_start("SacramentoOS public GitHub statistics", 410),
         text(84,34,"SACRAMENTO // PROFILE TELEMETRY",18,"gold",'font-weight="bold"'),
         text(1074,34,str(dates[0])+" / "+stamp,13,"muted",'text-anchor="end"')]
    for i,(label,value) in enumerate([("CONTRIBUTIONS",data["total"]),("PUBLIC REPOS",data["repos"]),("STARS RECEIVED",data["stars"]),("FOLLOWERS",data["followers"]),("ACTIVE DAYS",active),("BEST STREAK / DAYS",best)]):
        x=24+(i%3)*354; y=76+(i//3)*90
        a.extend([rect(x,y,342,78),text(x+16,y+24,label,13,"muted"),text(x+16,y+61,value,30,"green",'font-weight="bold"')])
    a.append(text(24,283,"$ achievements --verified",16,"gold"))
    for i,(label,value,goal) in enumerate([("FIRST SIGNAL",data["total"],1),("TEN ACTIVE DAYS",active,10),("CENTURY",data["total"],100),("WEEK STREAK",best,7)]):
        x=24+i*265; y=298; achieved=value>=goal
        color="#75e7aa" if achieved else "#66766c"
        a.extend([rect(x,y,253,74,stroke=color),text(x+12,y+20,label,12,"gold"),text(x+12,y+40,"UNLOCKED" if achieved else "IN PROGRESS",13,"green" if achieved else "muted"),text(x+12,y+60,f"{min(value,goal)}/{goal}",13,"muted")])
    a.append(text(24,395,"Source: GitHub API · returned calendar period · custom milestones",12,"muted"))
    a.append("</svg>")
    b=[svg_start("SacramentoOS contribution arcade, returned public-profile calendar", 330),text(84,34,"SACRAMENTO // CONTRIBUTION ARCADE",18,"gold",'font-weight="bold"'),text(1074,34,str(dates[0])+" / "+stamp,13,"muted",'text-anchor="end"'),text(24,80,f"{data['total']} contributions  /  {active} active days  /  streak: {current} d",15,"green")]
    start=dates[0]-dt.timedelta(days=(dates[0].weekday()+1)%7)
    palette=["#202b2e","#215740","#29835b","#45b37e","#8aefaa"]
    for date,count in zip(dates,counts):
        delta=(date-start).days; w,r=divmod(delta,7)
        x=54+w*18; y=110+r*19
        level=0 if count==0 else 1 if count<=2 else 2 if count<=5 else 3 if count<=9 else 4
        b.append(f'<rect x="{x}" y="{y}" width="15" height="15" rx="3" fill="{palette[level]}"><title>{date}: {count} contributions</title></rect>')
        if date.day==1:
            b.append(text(x,103,date.strftime("%b"),10,"muted"))
    for y,label in [(1,"M"),(3,"W"),(5,"F")]: b.append(text(30,122+y*19,label,10,"muted"))
    b.extend(['<path d="M54 260H1046" stroke="#645439" stroke-dasharray="6 8"/>',
              '<g class="runner"><path d="M62 248a12 12 0 1 0 0 24l-9-12z" fill="#e5c17d"/><circle cx="51" cy="254" r="2" fill="#101519"/></g>',
              text(24,296,"ACTIVITY: 0",12,"muted")])
    for i,c in enumerate(palette): b.append(rect(125+i*22,285,16,16,c,"none",3))
    b.extend([text(239,296,"10+",12,"muted"),text(1075,296,"Animated arcade is decorative; cells are real calendar data.",12,"muted",'text-anchor="end"'),"</svg>"])
    return "\n".join(a)+"\n","\n".join(b)+"\n"

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--fixture",type=Path,help="Read synthetic data for offline tests only")
    p.add_argument("--output-dir",type=Path,default=ROOT/"assets")
    args=p.parse_args()
    if args.fixture and args.output_dir.resolve()==(ROOT/"assets").resolve():
        p.error("Synthetic fixtures require an isolated output directory")
    data=json.loads(args.fixture.read_text()) if args.fixture else collect(os.environ.get("GITHUB_TOKEN"))
    stats, arcade=render(data)
    import xml.etree.ElementTree as ET
    ET.fromstring(stats); ET.fromstring(arcade)
    args.output_dir.mkdir(parents=True,exist_ok=True)
    for name,content in [("profile-live.svg",stats),("arcade-live.svg",arcade)]:
        path=args.output_dir/name
        tmp=path.with_suffix(".tmp")
        tmp.write_text(content,encoding="utf-8")
        tmp.replace(path)
    print("SVGs validated and generated.")

if __name__=="__main__":
    main()
