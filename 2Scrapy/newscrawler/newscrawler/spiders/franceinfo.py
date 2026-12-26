import scrapy
from w3lib.html import remove_tags

from ..items import ArticleItem


class FranceinfoSpider(scrapy.Spider):
    name = "franceinfo"
    allowed_domains = ["www.franceinfo.fr"]
    start_urls = [
        "https://www.franceinfo.fr/monde.rss",
        "https://www.franceinfo.fr/politique.rss",
        "https://www.franceinfo.fr/france.rss",
        "https://www.franceinfo.fr/internet.rss",
    ]
    custom_settings = {"DOWNLOAD_DELAY": 1, "FEED_EXPORT_ENCODING": "utf-8"}

    def parse(self, response, **kwargs):
        # dans un flux RSS, chaque article est une balise <item>
        for article in response.xpath("//item"):
            yield ArticleItem(
                title=article.xpath("title/text()").extract_first(),
                image=article.xpath("enclosure/@url").extract_first(),
                description=remove_tags(article.xpath("description/text()").extract_first(default="")).strip(),
            )
