dict1 = {'piece': 'portion of a object or of material, produced by cutting',
         'patch': 'a piece of cloth or other material used to mend or strengthen a torn or weak point',
         'part': 'a piece or segment of something such as a whole or a set',
         'small':'less than normal',
         'with': 'having or possessing'
         }
keys = list(dict1.keys())
values = list(dict1.values())
lens = [len(x)for x in values]

max_len = max(lens)
min_len = min(lens)

max_index = lens.index(max_len)
min_index = lens.index(min_len)

print('max ', keys[max_index], values[max_index])
print('min', keys[min_index],values[min_index])
