# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
# from itemadapter import ItemAdapter


class SkyscannerScraperPipeline:
    def process_item(self, item, spider):
        return item

import json
import pandas as pd
from datetime import datetime
class SkyscannerScraperPipeline:
    def open_spider(self, spider):
        self.items = []
    
    def close_spider(self, spider):
        # Save to JSON
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'skyscanner_flights_{timestamp}.json'
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.items, f, indent=2, ensure_ascii=False)
        
        # Also save to CSV using pandas
        df = pd.DataFrame(self.items)
        csv_filename = f'skyscanner_flights_{timestamp}.csv'
        df.to_csv(csv_filename, index=False)
        
        spider.logger.info(f'Saved {len(self.items)} items to {filename} and {csv_filename}')
    
    def process_item(self, item, spider):
        self.items.append(dict(item))
        return item


