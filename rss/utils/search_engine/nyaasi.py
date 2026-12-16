from rss.utils.feed_utils import parse
from rss.utils.search_engine.base import SearchEngine
from urllib.parse import quote_plus


class NyaaSiSearch(SearchEngine):
    name = "NyaaSi"
    url = "https://nyaa.si/"

    fields = {
        "query": "q",
        "category": "c",
        "user": "u",
        "filter": "f",
    }

    filter_options = {
        "0": "No filter",
        "1": "No remakes",
        "2": "Trusted only",
    }

    category_options = {
        "0_0": "All",
        "1_0": "Anime",
        "1_1": "Anime - Music Video",
        "1_2": "Anime - English-translated",
        "1_3": "Anime - Non-English-translated",
        "1_4": "Anime - Raw",
        "2_0": "Audio",
        "2_1": "Audio - Lossless",
        "2_2": "Audio - Lossy",
        "3_0": "Literature",
        "3_1": "Literature - English-translated",
        "3_2": "Literature - Non-English-translated",
        "3_3": "Literature - Raw",
        "4_0": "Live Action",
        "4_1": "Live Action - English-translated",
        "4_2": "Live Action - Idol/Promotional Video",
        "4_3": "Live Action - Non-English-translated",
        "4_4": "Live Action - Raw",
        "5_0": "Pictures",
        "5_1": "Pictures - Graphics",
        "5_2": "Pictures - Photos",
        "6_0": "Software",
        "6_1": "Software - Applications",
        "6_2": "Software - Games",
    }

    def search(self, **kwargs):
        url = f"{self.url}?page=rss"
        for k, v in kwargs.items():
            url += f"&{k}={quote_plus(v)}"

        return parse(url).entries
