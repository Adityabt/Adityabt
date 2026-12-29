import json
import os
import urllib.request
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USER = os.environ.get("PROFILE_USER", "Adityabt")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
LEVELS = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}
COLORS = ["#ffffff", "#4d5663", "#7f8b9b", "#b9c1cc", "#f2f3f5"]
SNAKE = "#cfa78c"
PITCH = 15
LEFT = 25
TOP = 114
STEP = 0.085
LENGTH = 6
YEAR_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionYears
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
TOTAL_QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar { totalContributions }
    }
  }
}
"""


def request(query, **variables):
    call = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": USER, **variables}}).encode(),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(call, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        raise SystemExit(f"GitHub API error: {payload['errors']}")
    return payload["data"]["user"]["contributionsCollection"]


def fetch():
    data = request(YEAR_QUERY)
    overall = sum(
        request(TOTAL_QUERY, **{"from": f"{year}-01-01T00:00:00Z", "to": f"{year}-12-31T23:59:59Z"})[
            "contributionCalendar"
        ]["totalContributions"]
        for year in data["contributionYears"]
    )
    return data, overall


def summarize(data):
    calendar = data["contributionCalendar"]
    cells = {}
    best = run = 0
    for column, week in enumerate(calendar["weeks"]):
        for day in week["contributionDays"]:
            cells[(column, day["weekday"])] = LEVELS[day["contributionLevel"]]
            run = run + 1 if day["contributionCount"] else 0
            best = max(best, run)
    repositories = {
        item["repository"]["nameWithOwner"]
        for key, group in data.items()
        if key.endswith("ByRepository")
        for item in group
    }
    return calendar["totalContributions"], len(repositories), best, cells


def search(start, goals, blocked, columns):
    queue = deque([start])
    previous = {start: None}
    while queue:
        spot = queue.popleft()
        if spot in goals:
            path = []
            while spot != start:
                path.append(spot)
                spot = previous[spot]
            return path[::-1]
        for dx, dy in ((1, 0), (0, 1), (0, -1), (-1, 0)):
            following = (spot[0] + dx, spot[1] + dy)
            inside = -1 <= following[0] <= columns and -1 <= following[1] <= 7
            if inside and following not in previous and following not in blocked:
                previous[following] = spot
                queue.append(following)
    return None


def plan(cells):
    columns = max(column for column, _ in cells) + 1
    remaining = {spot: level for spot, level in cells.items() if level}
    home = (-1, -1)
    route = [home]
    eaten = {}
    for level in range(1, 5):
        while True:
            goals = {spot for spot, value in remaining.items() if value <= level}
            if not goals:
                break
            body = set(route[-LENGTH:-1])
            avoid = {spot for spot, value in remaining.items() if value > level}
            path = (
                search(route[-1], goals, body | avoid, columns)
                or search(route[-1], goals, body, columns)
                or search(route[-1], goals, set(), columns)
            )
            for spot in path:
                route.append(spot)
                if spot in remaining:
                    eaten[spot] = len(route) - 1
                    del remaining[spot]
    route += search(route[-1], {home}, set(route[-LENGTH:-1]), columns) or search(route[-1], {home}, set(), columns)
    return route, eaten


def draw(text, glyphs, x, y, color):
    parts = []
    for character in text:
        width, path = glyphs[character]
        if path:
            parts.append(f'<path transform="translate({x:.2f} {y})" fill="{color}" d="{path}"/>')
        x += width
    return "".join(parts), x


def measure(text, glyphs):
    return sum(glyphs[character][0] for character in text)


def headline(template, stats):
    digits, letters = template["digits"], template["letters"]
    widths = [max(measure(value, digits), measure(label, letters)) for value, label in stats]
    gap = (780 - sum(widths)) / (len(stats) - 1)
    x = 30
    parts = []
    for (value, label), width in zip(stats, widths):
        parts.append(draw(value, digits, x, 52, "#f5f6f8")[0])
        parts.append(draw(label, letters, x, 76, "#a9acb5")[0])
        x += width + gap
    return "".join(parts)


def position(spot):
    return LEFT + spot[0] * PITCH, TOP + spot[1] * PITCH


def board(cells):
    route, eaten = plan(cells)
    steps = len(route) - 1
    duration = steps * STEP
    empty = []
    filled = []
    styles = []
    for index, (spot, level) in enumerate(cells.items()):
        x, y = position(spot)
        empty.append(f"M{x + 2.5} {y}h6q2.5 0 2.5 2.5v6q0 2.5 -2.5 2.5h-6q-2.5 0 -2.5 -2.5v-6q0 -2.5 2.5 -2.5z")
        if level:
            moment = eaten[spot] / steps * 100
            styles.append(
                f"@keyframes e{index}{{0%,{moment:.2f}%{{opacity:1}}{moment + 0.15:.2f}%,99%{{opacity:0}}100%{{opacity:1}}}}"
            )
            filled.append(
                f'<rect x="{x}" y="{y}" width="11" height="11" rx="2.5" fill="{COLORS[level]}" '
                f'style="animation:e{index} {duration:.2f}s linear infinite"/>'
            )
    track = "M" + "L".join(f"{x} {y}" for x, y in map(position, route))
    snake = "".join(
        f'<rect x="{inset}" y="{inset}" width="{11 - 2 * inset:.1f}" height="{11 - 2 * inset:.1f}" rx="{3.2 - inset * 0.4:.1f}" '
        f'fill="{SNAKE}"><animateMotion dur="{duration:.2f}s" begin="{part * STEP - duration:.3f}s" '
        f'repeatCount="indefinite" calcMode="linear" path="{track}"/></rect>'
        for part, inset in reversed([(part, round(part * 0.4, 1)) for part in range(LENGTH)])
    )
    grid = f'<path d="{"".join(empty)}" fill="#fff" fill-opacity=".07"/>'
    return grid + "".join(filled) + snake, "".join(styles)


def main():
    template = json.loads((ROOT / "scripts" / "activity-template.json").read_text())
    data, overall = fetch()
    total, repositories, best, cells = summarize(data)
    stats = (
        (f"{total:,}", "Contributions in the last year"),
        (f"{overall:,}", "Overall contributions"),
        (str(repositories), "Repositories"),
        (str(best), "Longest streak in days"),
    )
    body, styles = board(cells)
    title = f"{total} contributions in the last year, {overall} overall"
    for theme, source in template["templates"].items():
        output = (
            source.replace("@@TITLE@@", title)
            .replace("@@CSS@@", styles)
            .replace("@@BODY@@", headline(template, stats) + body)
        )
        (ROOT / "assets" / f"activity-{theme}.svg").write_text(output)
    print(f"{total} this year, {overall} overall, {repositories} repositories, {best} day streak")


if __name__ == "__main__":
    main()
