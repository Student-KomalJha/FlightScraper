# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

# import scrapy


# class SkyscannerScraperItem(scrapy.Item):
#     # define the fields for your item here like:
#     # name = scrapy.Field()
#     pass



#**********************************************************************************************************************
import scrapy

class FlightItem(scrapy.Item):
    '''Define the structure of scraped flight data'''
    # Search parameters
    origin = scrapy.Field()
    destination = scrapy.Field()
    departure_date = scrapy.Field()
    return_date = scrapy.Field()

    # Flight details
    airline = scrapy.Field()
    flight_number = scrapy.Field()
    departure_time = scrapy.Field()  # जोड़ा गया
    arrival_time = scrapy.Field()
    duration = scrapy.Field()  # जोड़ा गया
    stops = scrapy.Field()  # जोड़ा गया

    # Pricing
    price = scrapy.Field()
    currency = scrapy.Field()

    # Metadata
    scraped_at = scrapy.Field()
    url = scrapy.Field()






