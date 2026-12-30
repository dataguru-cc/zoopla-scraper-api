# Zoopla Scraper API

Scrape Zoopla with a JSON API. This repo has working Python examples for DataGuru's Zoopla scraper APIs: Zoopla UK Property Search and Zoopla Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0018 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Zoopla APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Zoopla UK Property Search](#zoopla-uk-property-search) | Search residential properties for sale or to rent across the UK on Zoopla. | $0.0018 | [https://dataguru.cc/apis/zoopla-search/](https://dataguru.cc/apis/zoopla-search/) |
| [Zoopla Property Details](#zoopla-property-details) | Extract UK property details, price, estimates, features, floorplans, and EPC rating on Zoopla. | $0.0018 | [https://dataguru.cc/apis/zoopla-property-details/](https://dataguru.cc/apis/zoopla-property-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/zoopla-scraper-api.git
cd zoopla-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py zoopla-search
```

## Examples

Every example covers all 2 Zoopla APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O zoopla.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Zoopla UK Property Search

Search residential properties for sale or to rent across the UK on Zoopla.

- Endpoint: `POST https://api.dataguru.cc/api/v1/zoopla/search`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/zoopla-search/
- Documentation: https://dataguru.cc/documentation/zoopla-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `listing_type` | string | no | Listing type: sale, rent Default: `sale`. |
| `page` | integer | no | Page number Default: `1`. |
| `query` | string | yes | UK town, city, or postcode, e.g. London, Manchester |

**Response fields:** `query`, `url`, `listing_type`, `total_results`, `results`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zoopla/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "London"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "London",
  "url": "https://www.zoopla.co.uk/for-sale/property/london/?pn=1",
  "listing_type": "sale",
  "page": 1,
  "total_results": 50000,
  "results": [
    {
      "property_id": "74642685",
      "url": "https://www.zoopla.co.uk/for-sale/details/74642685/",
      "price": {
        "amount": 269950,
        "currency": "GBP",
        "display_price": "£269,950",
        "price_qualifier": null
      },
      "bedrooms": 2,
      "bathrooms": 1,
      "receptions": 1,
      "property_type": null,
      "address": "Memorial Close, Heston TW5",
      "summary": "Offered to the market with no onward chain and benefiting from an exceptionally long lease of approximately 940 years, this ...",
      "main_image": "https://lid.zoocdn.com/645/430/3f3ce5ebe066124f43053b73a8c41c79afe45889.jpg:p",
      "agent": {
        "branch_name": "DBK Estate Agents - Heston",
        "logo_url": "https://st.zoocdn.com/zoopla_static_agent_logo_(628196).png"
      },
      "added_or_reduced": "Listed on 30th Oct 2026"
    },
    {
      "property_id": "71705677",
      "url": "https://www.zoopla.co.uk/for-sale/details/71705677/",
      "price": {
        "amount": 290000,
        "currency": "GBP",
        "display_price": "£290,000",
        "price_qualifier": null
      },
      "bedrooms": 2,
      "bathrooms": 1,
      "receptions": 1,
      "property_type": null,
      "address": "Ashburton Road, Croydon CR0",
      "summary": "Lovely two bedroom ground floor maisonette in this purpose built block just a short walk from Addiscombe High Street and tram ...",
      "main_image": "https://lid.zoocdn.com/645/430/d0c9e5426d725dfa1097ea36a7f44a67417d9469.jpg:p",
      "agent": {
        "branch_name": "Streets Ahead - Croydon",
        "logo_url": "https://st.zoocdn.com/zoopla_static_agent_logo_(773845).png"
      },
      "added_or_reduced": "Listed on 3rd Nov 2025"
    },
    {
      "property_id": "73361426",
      "url": "https://www.zoopla.co.uk/for-sale/details/73361426/",
      "price": {
        "amount": 455000,
        "currency": "GBP",
        "display_price": "£455,000",
        "price_qualifier": null
      },
      "bedrooms": 1,
      "bathrooms": 1,
      "receptions": 1,
      "property_type": null,
      "address": "Rendel House, 20 Goodluck Hope, London E14",
      "summary": "Positioned on the third floor of the sought after Goodluck Hope development, this immaculate west facing apartment offers a ...",
      "main_image": "https://lid.zoocdn.com/645/430/e97d5660e2e0dfdf38ff6b1fdeb1833ba1e32371.jpg:p",
      "agent": {
        "branch_name": "JOHNS&CO - Canning Town",
        "logo_url": "https://st.zoocdn.com/zoopla_static_agent_logo_(505166).png"
      },
      "added_or_reduced": "Listed on 3rd Jun 2026"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Zoopla UK Property Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Zoopla Property Details

Extract UK property details, price, estimates, features, floorplans, and EPC rating on Zoopla.

- Endpoint: `POST https://api.dataguru.cc/api/v1/zoopla/property-details`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/zoopla-property-details/
- Documentation: https://dataguru.cc/documentation/zoopla-property-details/

The examples find the `target` with [Zoopla UK Property Search](#zoopla-uk-property-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Zoopla listing URL or property ID |

**Response fields:** `target`, `url`, `property_id`, `title`, `property_type`, `description`, `key_features`, `address`, `pricing`, `specs`, `regional_property`, `images`, `floorplans`, `nearest_stations`, `neighbourhood`, `agent`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zoopla/property-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "target": "https://www.zoopla.co.uk/for-sale/details/74642685/",
  "url": "https://www.zoopla.co.uk/for-sale/details/74642685/",
  "property_id": "74642685",
  "title": "2 bed flat for sale Memorial Close, Heston TW5",
  "property_type": "Flat",
  "description": "No Onward Chain + Approx. 940 Years Lease\n\nSecond Floor Apartment - Circa 670 Sq.Ft\n\nTwo Double Bedrooms (Principle Bedroom with Fitted Wardrobes)\n\nL Shaped Reception Room\n\nWell Proportioned Separate Kitchen\n\nFamily Bathroom\n\nInternal Storage Solutions\n\nGarage in Block + On Street Parking\n\nCommunal Gardens\n\nPart Triple Glazed Windows + Gas Central Heating\n\nOffered to the market with no onward…",
  "key_features": [],
  "address": {
    "display_address": "Memorial Close, Heston TW5",
    "outcode": "TW5",
    "incode": null,
    "latitude": 51.485733,
    "longitude": -0.377725
  },
  "pricing": {
    "amount": 269950,
    "currency": "GBP",
    "display_price": "£269,950",
    "price_qualifier": null,
    "price_per_sqft": "£403/sq. ft"
  },
  "specs": {
    "bedrooms": 2,
    "bathrooms": 1,
    "receptions": 1,
    "floor_area": "670 sq. ft"
  },
  "regional_property": {
    "tenure": "Leasehold (940 years)",
    "lease_years_remaining": 940,
    "council_tax_band": "C",
    "epc_rating": "D",
    "service_charge": "£1,638 per year",
    "ground_rent": "Ask agent"
  },
  "images": [
    "https://lid.zoocdn.com/u/480/360/3f3ce5ebe066124f43053b73a8c41c79afe45889.jpg:p",
    "https://lid.zoocdn.com/u/1024/768/3f3ce5ebe066124f43053b73a8c41c79afe45889.jpg:p",
    "https://lid.zoocdn.com/u/480/360/3f3ce5ebe066124f43053b73a8c41c79afe45889.jpg",
    "https://lid.zoocdn.com/u/1024/768/3f3ce5ebe066124f43053b73a8c41c79afe45889.jpg",
    "https://lid.zoocdn.com/u/480/360/1d3b85764519acd5af23cce1a1b4d752d8d09c92.jpg:p"
  ],
  "floorplans": [],
  "nearest_stations": [
    {
      "name": "Hounslow West",
      "distance_miles": 0.9,
      "types": [
        "Train Station"
      ]
    },
    {
      "name": "Hounslow Central",
      "distance_miles": 1.1,
      "types": [
        "Train Station"
      ]
    },
    {
      "name": "Osterley",
      "distance_miles": 1.1,
      "types": [
        "Train Station"
      ]
    }
  ],
  "neighbourhood": {
    "assigned_schools": [
      {
        "name": "Tarbiyyah Secondary School for Boys",
        "distance_miles": 0.11,
        "type": "Independent",
        "phase": "Other independent school",
        "gender": "Boys",
        "rating": "No Rating Available",
        "rating_body": "OFSTED"
      },
      {
        "name": "Tarbiyyah Primary School",
        "distance_miles": 0.11,
        "type": "Independent",
        "phase": "Other independent school",
        "gender": "Mixed",
        "rating": "Good",
        "rating_body": "OFSTED"
      }
    ],
    "shopping_and_markets": [],
    "transport_links": [
      {
        "name": "Hounslow West",
        "distance_miles": 0.9,
        "types": [
          "Train Station"
        ]
      },
      {
        "name": "Hounslow Central",
        "distance_miles": 1.1,
        "types": [
          "Train Station"
        ]
      }
    ]
  },
  "agent": {
    "branch_name": "DBK Estate Agents - Heston",
    "branch_url": "https://www.zoopla.co.uk/find-agents/branch/dbk-estate-agents-heston-heston-30996/",
    "logo_url": "https://st.zoocdn.com/zoopla_static_agent_logo_(628196).png",
    "phone": null
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Zoopla Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
