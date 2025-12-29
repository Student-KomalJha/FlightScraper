# # Scrapy settings for skyscanner_scraper project
# #
# # For simplicity, this file contains only settings considered important or
# # commonly used. You can find more settings consulting the documentation:
# #
# #     https://docs.scrapy.org/en/latest/topics/settings.html
# #     https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
# #     https://docs.scrapy.org/en/latest/topics/spider-middleware.html

# BOT_NAME = "skyscanner_scraper"

# SPIDER_MODULES = ["skyscanner_scraper.spiders"]
# NEWSPIDER_MODULE = "skyscanner_scraper.spiders"

# ADDONS = {}     


# # Crawl responsibly by identifying yourself (and your website) on the user-agent
# #USER_AGENT = "skyscanner_scraper (+http://www.yourdomain.com)"

# # Obey robots.txt rules
# # ROBOTSTXT_OBEY = True
# ROBOTSTXT_OBEY = False


# # Concurrency and throttling settings
# #CONCURRENT_REQUESTS = 16
# # CONCURRENT_REQUESTS_PER_DOMAIN = 1
# # DOWNLOAD_DELAY = 1

# # Disable cookies (enabled by default)
# #COOKIES_ENABLED = False

# # Disable Telnet Console (enabled by default)
# #TELNETCONSOLE_ENABLED = False

# # Override the default request headers:
# #DEFAULT_REQUEST_HEADERS = {
# #    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
# #    "Accept-Language": "en",
# #}

# # Enable or disable spider middlewares
# # See https://docs.scrapy.org/en/latest/topics/spider-middleware.html
# #SPIDER_MIDDLEWARES = {
# #    "skyscanner_scraper.middlewares.SkyscannerScraperSpiderMiddleware": 543,
# #}

# # Enable or disable downloader middlewares
# # See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
# #DOWNLOADER_MIDDLEWARES = {
# #    "skyscanner_scraper.middlewares.SkyscannerScraperDownloaderMiddleware": 543,
# #}

# # Enable or disable extensions
# # See https://docs.scrapy.org/en/latest/topics/extensions.html
# #EXTENSIONS = {
# #    "scrapy.extensions.telnet.TelnetConsole": None,
# #}

# # Configure item pipelines
# # See https://docs.scrapy.org/en/latest/topics/item-pipeline.html
# #ITEM_PIPELINES = {
# #    "skyscanner_scraper.pipelines.SkyscannerScraperPipeline": 300,
# #}

# # Enable and configure the AutoThrottle extension (disabled by default)
# # See https://docs.scrapy.org/en/latest/topics/autothrottle.html
# #AUTOTHROTTLE_ENABLED = True
# # The initial download delay
# #AUTOTHROTTLE_START_DELAY = 5
# # The maximum download delay to be set in case of high latencies
# #AUTOTHROTTLE_MAX_DELAY = 60
# # The average number of requests Scrapy should be sending in parallel to
# # each remote server
# #AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# # Enable showing throttling stats for every response received:
# #AUTOTHROTTLE_DEBUG = False

# # Enable and configure HTTP caching (disabled by default)
# # See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html#httpcache-middleware-settings
# #HTTPCACHE_ENABLED = True
# #HTTPCACHE_EXPIRATION_SECS = 0
# #HTTPCACHE_DIR = "httpcache"
# #HTTPCACHE_IGNORE_HTTP_CODES = []
# #HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

# # Set settings whose default value is deprecated to a future-proof value
# # FEED_EXPORT_ENCODING = "utf-8"      ************

# #***************************************************************************************************************

# #configure maximum concurrent requests
# CONCURRENT_REQUESTS = 1

# #configure Delay between requests(in seconds)
# DOWNLOAD_DELAY = 3
# RANDOMIZE_DOWNLOAD_DELAY = True          




# #Disable cookies(some sites use this for tracking)
# COOKIES_ENABLED = True

# #override the default request headers
# DEFAULT_REQUEST_HEADERS = {
#  'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
#  'Accept-Language': 'en-US,en;q=0.9',
#  'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
# }

# #Enable and configure HTTP cashing
# HTTPCACHE_ENABLED = True
# HTTPCACHE_EXPIRATION_SECS = 86400
# HTTPCACHE_DIR = 'httpcache'

# #Configure item pipelines
# ITEM_PIPELINES = {
#     'skyscanner_scraper.pipelines.SkyscannerScraperPipeline': 300,
# }


# # AutoThrottle settings
# AUTOTHROTTLE_ENABLED = True
# AUTOTHROTTLE_START_DELAY = 5
# AUTOTHROTTLE_MAX_DELAY = 60
# AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# # Log level
# LOG_LEVEL = 'INFO'



BOT_NAME = "skyscanner_scraper"

SPIDER_MODULES = ["skyscanner_scraper.spiders"]
NEWSPIDER_MODULE = "skyscanner_scraper.spiders"

LOG_LEVEL = "INFO"

CONCURRENT_REQUESTS = 1
DOWNLOAD_DELAY = 3

AUTOTHROTTLE_ENABLED = True
HTTPCACHE_ENABLED = True
