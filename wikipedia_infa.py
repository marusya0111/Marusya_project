import mwclient
user_agent = 'MyCoolTool/0.2 (xyz@example.org)'
site = mwclient.Site('en.wikipedia.org', clients_useragent=user_agent)
page = site.pages['Leipäjuusto']
page.text()
[x for x in page.categories()]
