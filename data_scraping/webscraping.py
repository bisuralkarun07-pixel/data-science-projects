
import scrapy
from scrapy.crawler import CrawlerProcess


class Spidey(scrapy.Spider):
    name = 'spidey'

    start_urls = ['https://books.toscrape.com/']

    def parse(self, response):
        # Select all book containers
        book_blocks = response.css('.product_pod')

        for book in book_blocks:
            # Extract individual book link
            book_link = book.css('h3 a::attr(href)').get()

            # Follow the book link
            yield response.follow(
                url=book_link,
                callback=self.parse_inner
            )

        # Follow next page
        next_page = response.css('li.next a::attr(href)').get()

        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_inner(self, response):
        # Extract book details
        title = response.css('.product_main h1::text').get()
        price = response.css('.product_main .price_color::text').get()
        availability = response.css(
            '.product_main .availability::text'
        ).getall()

        yield {
            'title': title,
            'price': price,
            'availability': ' '.join(availability).strip()
        }


process = CrawlerProcess()
process.crawl(Spidey)
process.start()
