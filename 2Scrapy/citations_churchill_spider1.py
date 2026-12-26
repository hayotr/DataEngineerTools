import scrapy


class ChurchillQuotesSpider(scrapy.Spider):
    name = "citations de Churchill"
    start_urls = ["https://evene.lefigaro.fr/citations/winston-churchill"]
    custom_settings = {"FEED_EXPORT_ENCODING": "utf-8"}

    def parse(self, response):
        for cit in response.xpath('//article[@class="fig-quote"]'):
            text = cit.xpath('.//p[@class="fig-quote__text"]/a/text()').extract_first(default="")
            author = cit.xpath('.//a[contains(@class, "fig-credit__author")]/text()').extract_first(default="")

            if not text or "Churchill" not in author:
                self.logger.info(f"Citation ignorée, auteur : {author}")
                continue

            yield {
                "text": text.strip().strip("\u201c\u201d"),
                "author": author.strip(),
            }
