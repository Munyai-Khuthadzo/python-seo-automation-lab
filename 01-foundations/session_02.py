keyword = 'technical seo audit'

print('The keyword is:',keyword)

print ('Character count:',len(keyword))

messy = "  Technical SEO Audit  "
print('Messy length is:',len(messy))

clean = messy.strip()
print('Clean length is:',len(clean))

normalised = clean.lower()
print('Normalised keyword:',normalised)

keywords = ["technical seo audit",
            "keyword research",
            "core web vitals"]

print('List keywords:',keywords)
print('Second kw:',keywords[1])

keywords.append("link building")
print('Length of kw list:',len(keywords))

keyword_data = {"keyword":"technical seo audit","volume": 880}
print('kw info:',keyword_data)
print('Kw volume:',keyword_data['volume'])

keyword_table = [{"keyword":"technical seo audit", "volume": 880},
                 {"keyword":"keyword research", "volume":1900}
                 ]

print('Kw table:',keyword_table)
print('Volume of kw2:',keyword_table[1]["volume"])