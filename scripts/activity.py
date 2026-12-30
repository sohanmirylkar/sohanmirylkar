"""Refresh only the marked profile section using public GitHub metadata."""
import json
import os
import re
from pathlib import Path
from datetime import datetime, timezone, timedelta
from urllib.request import Request, urlopen

USER = 'sohanmirylkar'
START = '<!-- public:start -->'
END = '<!-- public:end -->'


def get(endpoint):
    req = Request('https://api.github.com/users/' + USER + '/' + endpoint,
                  headers={'Authorization': 'Bearer '+os.environ['GITHUB_TOKEN']})
    with urlopen(req, timeout=30) as response:
        return json.load(response)


def summary(repos, events, today):
    public = [r for r in repos if not r['private'] and not r['fork']
              and re.fullmatch(r'[A-Za-z0-9_.-]+', r['name']) and r['name'] != USER]
    if not public:
        raise ValueError('Missing public repository data')
    def links(key):
        ordered = sorted(public, key=lambda r: r[key] or '', reverse=True)
        return ' · '.join(f"[{r['name']}](https://github.com/{USER}/{r['name']})"
                          for r in ordered[:3])
    days = [(today-timedelta(days=i)).isoformat() for i in reversed(range(28))]
    pushes = [e['created_at'][:10] for e in events if e['type']=='PushEvent'
              and e['public'] and e['repo']['name'] != USER+'/'+USER]
    counts = [pushes.count(day) for day in days]
    bars = ''.join('·▂▄▆█'[min(n, 4)] for n in counts)
    stars = sum(r['stargazers_count'] for r in public)
    notes = re.findall(r'^## ([A-Za-z0-9 ]+)$', Path('lab/README.md').read_text(), re.M)
    reading = ' · '.join(f"[{title}](lab/README.md#{title.lower().replace(' ', '-')})"
                         for title in notes[:3])
    return (f"**{len(public)} public projects** · {stars} stars · Updated {today} UTC  \n"
            f"Recently pushed · {links('pushed_at')}  \nNewest · {links('created_at')}\n\n"
            f"`{bars}` {sum(counts)} public pushes visible in the last 28 days. "
            "Sampled from the latest 100 public events. Excludes this profile.\n\n"
            f"Notebook · {reading}")


def replace(source, block):
    if source.count(START)!=1 or source.count(END)!=1 or source.index(START)>source.index(END):
        raise ValueError('Check README markers')
    return source.split(START)[0]+START+'\n'+block+'\n'+END+source.split(END)[1]


if __name__ == '__main__':
    repos = []
    for page in range(1, 101):
        batch = get(f'repos?type=owner&per_page=100&page={page}')
        repos.extend(batch)
        if len(batch)<100:
            break
    block = summary(repos, get('events/public?per_page=100'), datetime.now(timezone.utc).date())
    readme = Path('README.md')
    readme.write_text(replace(readme.read_text(), block))
