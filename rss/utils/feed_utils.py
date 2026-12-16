import logging
import re
from typing import List

import feedparser
import zoneinfo

from datetime import datetime
from time import mktime

from django.utils import timezone

from rss.clients.backends import get_torrent_client
from rss.models import Feed, Torrent

logger = logging.getLogger(__name__)


def preprocess(entries):
    utc = zoneinfo.ZoneInfo("Etc/UTC")
    for entry in entries:
        # add proper timezone-aware datetime property from time_struct
        timestamp = mktime(entry.published_parsed)
        entry.pub = datetime.fromtimestamp(timestamp).replace(tzinfo=utc)


def parse(feed_url: str):
    d = feedparser.parse(feed_url)
    preprocess(d.entries)
    return d


def get_torrents(feed: Feed) -> List[Torrent]:
    d = parse(feed.url)

    if feed.chronological:
        d.entries.sort(key=lambda x: x.pub)

    if feed.regex_filter:
        re_filter = re.compile(feed.regex_filter)
        d.entries = [e for e in d.entries if re_filter.search(e.title)]

    if feed.ignore_older_than:
        d.entries = [e for e in d.entries if e.pub > feed.ignore_older_than]

    if feed.ignore_newer_than:
        d.entries = [e for e in d.entries if e.pub < feed.ignore_newer_than]

    torrents = []

    for entry in d.entries:
        torrent, created = Torrent.objects.get_or_create(
            title=entry.title,
            link=entry.link,
            published=entry.pub,
            feed=feed,
            torrent_client=feed.torrent_client,
        )
        torrents.append(torrent)

        if created:
            torrent.feed.last_added = timezone.now()
            torrent.feed.save()

    return torrents


def send_torrent(torrent_id):
    torrent = Torrent.objects.get(id=torrent_id)
    torrent_client = get_torrent_client(client=torrent.torrent_client)

    torrent_names = torrent_client.get_torrent_names()

    if torrent.title in torrent_names:
        return

    torrent_client.add_torrent(
        torrent=torrent.link,
        download_dir=torrent.feed.download_dir or None,
        paused=torrent.feed.start_paused,
    )

    logger.info(f"Sent torrent '{torrent.title}' to '{torrent_client.tc_info.name}'")


def parse_feed(feed_id):
    feed = Feed.objects.get(id=feed_id)

    feed.last_check = timezone.now()
    feed.save()

    if not feed.torrent_client:
        return None

    now = timezone.now()
    if feed.expires_at is not None and feed.expires_at < now:
        feed.enabled = False
        feed.save()
        return None

    torrents = get_torrents(feed)

    return torrents
