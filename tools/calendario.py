"""Atualiza src/dist/github-calendar.json com as contribuições públicas do perfil.

Roda no GitHub Actions (workflow "Atualizar calendário"), que fornece GITHUB_TOKEN.
Formato de cada dia: [data, contribuições, nível de 0 a 4].
"""
import json
import os
import pathlib
import urllib.request

LEVELS = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}
QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
  totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}"""

request = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": QUERY, "variables": {"login": os.environ.get("LOGIN", "lucasouzadev")}}).encode(),
    headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
)
calendar = json.load(urllib.request.urlopen(request))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
days = [[d["date"], d["contributionCount"], LEVELS[d["contributionLevel"]]]
        for week in calendar["weeks"] for d in week["contributionDays"]]
out = pathlib.Path(__file__).resolve().parents[1] / "src" / "dist" / "github-calendar.json"
out.write_text(json.dumps(days, separators=(",", ":")))
print(f"{len(days)} dias, {calendar['totalContributions']} contribuições, de {days[0][0]} a {days[-1][0]}")
