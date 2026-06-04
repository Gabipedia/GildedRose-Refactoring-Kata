# -*- coding: utf-8 -*-

class ItemUpdater(object):
    
    MIN_QUALITY = 0
    MAX_QUALITY = 50

    def classic_item(self, item):
        if item.sell_in > 0:
            quality_degradation = -1
        else:
            quality_degradation = -2
        item.quality = min(item.quality+quality_degradation, self.MIN_QUALITY)
        item.sell_in -= 1
    
    def maturing_item(self, item):
        if item.sell_in > 0:
            quality_maturation = 1
        else:
            quality_maturation = 2
        item.quality = min(item.quality+quality_maturation, self.MAX_QUALITY)
        item.sell_in -= 1

    def legendary_item(self, item):
        pass
    
    def event_item(self, item):
        if item.sell_in > 10:
            quality_maturation = 1
        elif item.sell_in > 5:
            quality_maturation = 2
        elif item.sell_in > 0:
            quality_maturation = 3
        else:
            quality_maturation = -self.MAX_QUALITY
        item.quality = max(min(item.quality+quality_maturation, self.MAX_QUALITY), self.MIN_QUALITY)
        
    def conjured_item(self, item):
        if item.sell_in > 0:
            quality_degradation = -2
        else:
            quality_degradation = -4
        item.quality = min(item.quality+quality_degradation, self.MIN_QUALITY)
        item.sell_in -= 1


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            if item.name != "Aged Brie" and item.name != "Backstage passes to a TAFKAL80ETC concert":
                if item.quality > 0:
                    if item.name != "Sulfuras, Hand of Ragnaros":
                        item.quality = item.quality - 1
            else:
                if item.quality < 50:
                    item.quality = item.quality + 1
                    if item.name == "Backstage passes to a TAFKAL80ETC concert":
                        if item.sell_in < 11:
                            if item.quality < 50:
                                item.quality = item.quality + 1
                        if item.sell_in < 6:
                            if item.quality < 50:
                                item.quality = item.quality + 1
            if item.name != "Sulfuras, Hand of Ragnaros":
                item.sell_in = item.sell_in - 1
            if item.sell_in < 0:
                if item.name != "Aged Brie":
                    if item.name != "Backstage passes to a TAFKAL80ETC concert":
                        if item.quality > 0:
                            if item.name != "Sulfuras, Hand of Ragnaros":
                                item.quality = item.quality - 1
                    else:
                        item.quality = item.quality - item.quality
                else:
                    if item.quality < 50:
                        item.quality = item.quality + 1


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
