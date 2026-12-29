import json
import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USER = os.environ.get("PROFILE_USER", "Adityabt")
TOKEN = os.environ["GITHUB_TOKEN"]
LEVELS = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}
COLORS = ["#ffffff", "#5b6675", "#8c99ab", "#c9b09e", "#f0ddd0"]
QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount contributionLevel weekday } }
      }
      commitContributionsByRepository(maxRepositories: 100) { repository { nameWithOwner } }
      pullRequestContributionsByRepository(maxRepositories: 100) { repository { nameWithOwner } }
      pullRequestReviewContributionsByRepository(maxRepositories: 100) { repository { nameWithOwner } }
      issueContributionsByRepository(maxRepositories: 100) { repository { nameWithOwner } }
    }
  }
}
"""


def fetch():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        raise SystemExit(f"GitHub API error: {payload['errors']}")
    return payload["data"]["user"]["contributionsCollection"]


def summarize(data):
    calendar = data["contributionCalendar"]
    cells = []
    best = run = 0
    for column, week in enumerate(calendar["weeks"]):
        for day in week["contributionDays"]:
            cells.append((column, day["weekday"], LEVELS[day["contributionLevel"]]))
            run = run + 1 if day["contributionCount"] else 0
            best = max(best, run)
    repositories = {
        item["repository"]["nameWithOwner"]
        for key, group in data.items()
        if key.endswith("ByRepository")
        for item in group
    }
    return calendar["totalContributions"], len(repositories), best, cells


def draw(text, glyphs, x, y, color):
    parts = []
    for character in text:
        width, path = glyphs[character]
        if path:
            parts.append(f'<path transform="translate({x:.2f} {y})" fill="{color}" d="{path}"/>')
        x += width
    return "".join(parts), x


def render(template, total, repositories, best, cells):
    body = []
    x = 30
    for value, label in (
        (total, "contributions this year"),
        (repositories, "repositories"),
        (best, "day best streak"),
    ):
        number, x = draw(str(value), template["digits"], x, 54, "#f5f6f8")
        text, x = draw(label, template["letters"], x + 10, 53, "#b9bcc4")
        body += [number, text]
        x += 34
    for column, row, level in cells:
        left = 26 + column * 14.9
        top = 80 + row * 15.4
        extra = (
            f'class="h" style="animation-delay:{column / 53 * 0.92 * 18:.2f}s"'
            if level
            else 'opacity=".09"'
        )
        body.append(
            f'<rect x="{left:.1f}" y="{top:.1f}" width="12" height="12" rx="4" fill="{COLORS[level]}" {extra}/>'
        )
    return "".join(body)


def main():
    template = json.loads((ROOT / "scripts" / "activity-template.json").read_text())
    total, repositories, best, cells = summarize(fetch())
    body = render(template, total, repositories, best, cells)
    for theme, source in template["templates"].items():
        output = source.replace("@@TITLE@@", f"{total} contributions in the last year").replace("@@BODY@@", body)
        (ROOT / "assets" / f"activity-{theme}.svg").write_text(output)
    print(f"{total} contributions, {repositories} repositories, {best} day best streak")


if __name__ == "__main__":
    main()
