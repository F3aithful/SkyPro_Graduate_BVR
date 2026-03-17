BASE_URL_V2 = "https://web-agr.chitai-gorod.ru/web/api/v2/products"
BASE_URL_V1 = "https://web-agr.chitai-gorod.ru/web/api/v1/"
TOKEN = "Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJodHRwczovL3VzZXItcmlnaHQiLCJzdWIiOjI4MDU0ODgxLCJpYXQiOjE3NzM3NDc3OTMsImV4cCI6MTc3Mzc1MTM5MywidHlwZSI6MjAsImp0aSI6IjAxOWNmYjliLTZmNTktN2Y3NC05NGNhLTllZDNjNWY4OThmOCIsInJvbGVzIjoxMH0.SKZWZm4thxB7quS2bAeLOToo42VFsSRXi6xfw7VGILdVzajsOrSDaPabNer-e1js5nAtE_MNV-wBdTn9kGasjgQ5EFK6QaYA6VE63mXo9Wq5l7jhEf8_b6MZ_OKPIexjAuKKxqCTjRW3o7O2hnGQ_SaltDcqb4uHpWAiaRNvzf0-jiPtdUtApR92a3Pj6KaQ-HOcfdRUlkbgLUNK0kLtkhYsBAQgKenkTSiHVEdbe531lzaL1_Ze19tfODI9ArpQ2DkDK8aCAGeacAJoqg9YsDdOXPrz5SsJGH3i6NQCqmFFKlZL9Nwco5KaDKPYOf6aWmpIB50hfAFlX23TZlol9A"
HEADERS = {
    "Authorization": TOKEN,
    "Content-Type": "application/json",
    "Accept": "application/json",
    "User-Agent": "Mozilla/5.0",
    "Origin": "https://www.chitai-gorod.ru",
    "Referer": "https://www.chitai-gorod.ru/"
}

list_books_params = {
    "include" : "productTexts,publisher",
    "forceFilters[categories]" : "18030",
    "products[page]" : "1"
}
