# Quick Start Guide

## 5-Minute Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up API Key
```bash
# Create .env file
echo "OPENAI_API_KEY=your_key_here" > .env
```

### 3. Test the System
```bash
# Test GEO optimizer
python test_geo.py

# Test Local SEO
python local_seo.py

# Test unified system
python unified_geo_local_seo.py
```

## Common Tasks

### Analyze Content
```python
from unified_geo_local_seo import UnifiedGEOLocalSEO, Location

system = UnifiedGEOLocalSEO()
location = Location(city="Philadelphia", state="PA")

result = system.analyze_content_for_location(
    "Your content here...",
    location,
    keywords=["restaurants"]
)

print(result.geo_scores)
system.close()
```

### Track Ranking
```python
from unified_geo_local_seo import UnifiedGEOLocalSEO, Location

system = UnifiedGEOLocalSEO()
location = Location(zip_code="19119")

ranking = system.track_ranking(
    "restaurants near me",
    location,
    "https://yourwebsite.com"
)

print(f"Rank: {ranking.get('organic_rank')}")
system.close()
```

### Generate Report
```bash
python enhanced_cli.py report --format html --days 30 --output report.html
```

### Start API Server
```bash
python api_server.py
# API available at http://localhost:5000
```

## Next Steps

1. Read the full [README.md](README.md)
2. Explore [example_usage.py](example_usage.py)
3. Check API documentation in [api_server.py](api_server.py)
4. Review CLI options: `python enhanced_cli.py --help`

