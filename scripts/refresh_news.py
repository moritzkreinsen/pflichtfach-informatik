"""Combine the checked-in catalogue with newer weekly data, never branch code."""
import json
import sys
import subprocess
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from news_data import ROOT, load_articles, write_json

def combine(base, updates):
    rows = {a['id']: a for a in base['articles']}
    urls = {a['url'] for a in rows.values()}
    cutoff = datetime.fromisoformat(base['last_success'])
    result = dict(base)
    for update in sorted(updates, key=lambda x: datetime.fromisoformat(x['last_success'])):
        if datetime.fromisoformat(update['last_success']) <= cutoff:
            continue
        for article in update['articles']:
            key = article['id']
            if key in rows:
                current = rows[key]
                review = json.loads(article['review'])
                previous = json.loads(current['review'])
                if (not current['manual'] and review.get('status') == 'verified'
                        and review.get('checked_at', 0) > previous.get('checked_at', 0)):
                    rows[key] = dict(current, **{k: article[k] for k in ('review','regions','reason')})
                if current['url'].startswith('https://news.google.com/') and not article['url'].startswith('https://news.google.com/') and article['url'] not in urls:
                    rows[key] = dict(rows[key], url=article['url'])
                    urls.add(article['url'])
                if not rows[key]['summary'] and article['summary_source']:
                    rows[key] = dict(rows[key], summary=article['summary'], summary_source=article['summary_source'])
                continue
            if article['url'] in urls or article['title'].strip().casefold() in {'portalsuche','kontakt','suche','impressum'}:
                continue
            rows[key] = article
            urls.add(article['url'])
        result['last_success'] = update['last_success']
    result['articles'] = sorted(rows.values(), key=lambda a: a['id'])
    return result

def refresh():
    base = load_articles()
    updates = []
    with TemporaryDirectory() as temp:
        path = Path(temp)/'articles.json'
        refs = subprocess.check_output(['git','for-each-ref','--format=%(refname)','refs/remotes/origin/data/news-*'],text=True)
        for ref in refs.splitlines():
            if not ref.split('-')[-1].isdigit():
                continue
            path.write_bytes(subprocess.check_output(['git','show',ref+':data/articles.json']))
            updates.append(load_articles(path))
    if len(sys.argv) == 2:
        updates.append(load_articles(sys.argv[1]))
    result = combine(base, updates)
    print('Beiträge vor und nach Abgleich',len(base['articles']),len(result['articles']))
    write_json(ROOT/'data/articles.json',result)

if __name__ == '__main__':
    refresh()
