# Unified GEO + Local SEO System with Monitoring & Tracking

A comprehensive system that combines **Generative Engine Optimization (GEO)** and **Local SEO** with advanced monitoring, tracking, and analytics capabilities. Optimize your content for AI-powered search engines while tracking local search performance.

## 🚀 Features

### GEO Optimization
- **Content Analysis**: Evaluate content across multiple dimensions (clarity, structure, comprehensiveness)
- **Content Optimization**: Generate optimized versions for better AI retrieval
- **Content Generation**: Create new GEO-optimized content from scratch
- **LLM-Powered**: Uses GPT-4 for intelligent content evaluation

### Local SEO
- **UULE Code Generation**: Generate location-based search URLs
- **Local SERP Checking**: Check local search results for any location
- **Ranking Tracking**: Monitor keyword rankings across locations
- **Local Pack Analysis**: Track local pack visibility

### Monitoring & Tracking
- **Historical Data**: SQLite database for tracking all analyses and rankings
- **Performance Reports**: Generate HTML and JSON reports
- **Trend Analysis**: Track ranking trends over time
- **Automated Monitoring**: Schedule regular checks

### API & CLI
- **REST API**: Full HTTP API for integration
- **Enhanced CLI**: Command-line interface for all operations
- **Batch Processing**: Analyze multiple content pieces efficiently

## 📦 Installation

1. **Clone or download this repository**

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up your OpenAI API key:**
```bash
# Copy the example environment file
cp env.example .env

# Edit .env and add your OpenAI API key
OPENAI_API_KEY=your_api_key_here
```

Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)

## 🎯 Quick Start

### Python API

```python
from unified_geo_local_seo import UnifiedGEOLocalSEO, Location

# Initialize the system
system = UnifiedGEOLocalSEO()

# Create location
location = Location(
    zip_code="19119",
    city="Philadelphia",
    state="Pennsylvania"
)

# Analyze content for location
content = "Your content here..."
result = system.analyze_content_for_location(
    content,
    location,
    keywords=["restaurants", "local food"]
)

print(f"GEO Scores: {result.geo_scores}")
print(f"Recommendations: {result.recommendations}")

# Track ranking
ranking = system.track_ranking(
    "restaurants near me",
    location,
    "https://yourwebsite.com"
)
print(f"Organic Rank: {ranking.get('organic_rank')}")

system.close()
```

### Command Line Interface

**Analyze content for location:**
```bash
python enhanced_cli.py analyze \
  --file content.txt \
  --city "Philadelphia" \
  --state "PA" \
  --keywords "restaurants,local food"
```

**Optimize content:**
```bash
python enhanced_cli.py optimize \
  --file content.txt \
  --zip-code "19119" \
  --output optimized.txt
```

**Track ranking:**
```bash
python enhanced_cli.py track \
  --keyword "restaurants" \
  --zip-code "19119" \
  --url "https://yourwebsite.com"
```

**Generate performance report:**
```bash
python enhanced_cli.py report \
  --format html \
  --days 30 \
  --output report.html
```

**View ranking trends:**
```bash
python enhanced_cli.py trends \
  --keyword "restaurants" \
  --city "Philadelphia" \
  --state "PA" \
  --days 30 \
  --chart trend.png
```

**Set up monitoring:**
```bash
python enhanced_cli.py monitor \
  --file content.txt \
  --locations "Philadelphia,PA;New York,NY" \
  --keywords "restaurants,food" \
  --frequency daily
```

### REST API Server

**Start the API server:**
```bash
python api_server.py
```

The API will run on `http://localhost:5000`

**Example API calls:**
```bash
# Analyze content
curl -X POST http://localhost:5000/api/geo/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Your content here...",
    "location": {"city": "Philadelphia", "state": "PA"},
    "keywords": ["restaurants"]
  }'

# Track ranking
curl -X POST http://localhost:5000/api/local-seo/track \
  -H "Content-Type: application/json" \
  -d '{
    "keyword": "restaurants",
    "url": "https://yourwebsite.com",
    "location": {"zip_code": "19119"}
  }'

# Get performance report
curl http://localhost:5000/api/reports/performance?days=30
```

## 📊 Key Features Explained

### GEO Optimization

GEO optimizes content so AI systems can:
- **Retrieve** it more effectively when relevant
- **Understand** it more accurately  
- **Present** it more usefully to users

**Optimization Principles:**
1. **Clarity**: Clear, unambiguous language
2. **Structure**: Well-organized with headings, lists, and formatting
3. **Comprehensiveness**: Complete information with proper context
4. **Context Richness**: Background information and related concepts
5. **Factual Accuracy**: Verifiable and accurate information

### Local SEO

**UULE Codes**: Universal URL Location Encoding allows you to:
- Emulate searches from specific locations
- Test local search results remotely
- Monitor rankings across multiple locations

**Local SERP Checking**:
- Check organic results for any keyword + location
- Analyze local pack visibility
- Track business listings and ratings

### Monitoring & Tracking

**Database Storage**:
- All GEO analyses are stored with timestamps
- Ranking history tracked over time
- Performance metrics calculated automatically

**Reports**:
- HTML reports with visualizations
- JSON reports for programmatic access
- Trend charts for ranking analysis

## 📖 API Reference

### UnifiedGEOLocalSEO

Main class for unified operations.

#### Methods

- `analyze_content_for_location(content, location, keywords=None, context=None)`: Combined GEO and Local SEO analysis
- `optimize_content_for_location(content, location, keywords=None, context=None, focus_areas=None)`: Optimize content for both GEO and Local SEO
- `track_ranking(keyword, location, target_url)`: Track ranking for specific keyword and location
- `get_performance_report(content_id=None, days=30)`: Generate performance report
- `get_ranking_trends(keyword, location, days=30)`: Get ranking trends over time
- `monitor_content_strategy(strategy)`: Set up automated monitoring

### Location

Represents a geographic location:
- `address`: Street address
- `zip_code`: ZIP code
- `city`: City name
- `state`: State name
- `country`: Country name (default: "United States")

### LocalSERPChecker

Check local search results:
- `check_local_serp(keyword, location, max_results=10)`: Check SERP for keyword and location
- `batch_check(keywords, location, max_results=10)`: Check multiple keywords

### MonitoringDatabase

Database operations:
- `save_geo_analysis(record)`: Save GEO analysis
- `save_local_seo_ranking(record)`: Save ranking data
- `get_geo_history(content_id, days)`: Get GEO history
- `get_ranking_history(keyword, location, days)`: Get ranking history
- `get_performance_summary(days)`: Get performance summary

## 🔧 Advanced Usage

### Custom GEO Configuration

```python
from geo_optimizer import GEOOptimizationConfig
from unified_geo_local_seo import UnifiedGEOLocalSEO

config = GEOOptimizationConfig(
    model="gpt-4-turbo-preview",
    temperature=0.5,
    max_tokens=1500,
    focus_areas=["clarity", "comprehensiveness"]
)

system = UnifiedGEOLocalSEO(geo_config=config)
```

### Content Location Strategy

```python
from unified_geo_local_seo import ContentLocationStrategy, Location

strategy = ContentLocationStrategy(
    content_id="content_123",
    target_locations=[
        Location(city="Philadelphia", state="PA"),
        Location(city="New York", state="NY")
    ],
    target_keywords=["restaurants", "food", "dining"],
    optimization_priority="balanced",  # 'geo', 'local_seo', or 'balanced'
    monitoring_enabled=True,
    monitoring_frequency="daily"
)

system.monitor_content_strategy(strategy)
```

### Generate Reports

```python
from reporting import ReportGenerator

generator = ReportGenerator(system)

# HTML report
html = generator.generate_html_report(
    content_id="content_123",
    days=30,
    output_path="report.html"
)

# Ranking trend chart
generator.generate_ranking_trend_chart(
    keyword="restaurants",
    location_str="Philadelphia, PA",
    days=30,
    output_path="trend.png"
)
```

## 🌐 API Endpoints

### GEO Endpoints
- `POST /api/geo/analyze` - Analyze content
- `POST /api/geo/optimize` - Optimize content

### Local SEO Endpoints
- `POST /api/local-seo/track` - Track ranking
- `POST /api/local-seo/check` - Check SERP
- `POST /api/uule/generate` - Generate UULE code

### Reports Endpoints
- `GET /api/reports/performance` - Get performance report
- `GET /api/reports/trends` - Get ranking trends

### Monitoring Endpoints
- `POST /api/monitor/setup` - Set up monitoring

## 📁 Project Structure

```
.
├── geo_optimizer.py          # Core GEO optimization
├── local_seo.py              # Local SEO and UULE generation
├── monitoring.py             # Monitoring and database
├── unified_geo_local_seo.py  # Unified orchestrator
├── reporting.py              # Reports and analytics
├── enhanced_cli.py           # Enhanced CLI
├── api_server.py             # REST API server
├── requirements.txt          # Dependencies
└── README.md                 # This file
```

## 🔍 Use Cases

1. **Content Optimization**: Optimize blog posts and web pages for AI search engines
2. **Local Business SEO**: Track and improve local search rankings
3. **Multi-Location Monitoring**: Monitor rankings across multiple locations
4. **Competitive Analysis**: Compare your content against competitors
5. **Performance Tracking**: Track improvements over time

## ⚙️ Configuration

### Environment Variables

```bash
OPENAI_API_KEY=your_key_here
PORT=5000                    # API server port
DEBUG=False                  # API debug mode
```

### Database

The system uses SQLite by default (`geo_local_seo_monitoring.db`). You can specify a custom path:

```python
system = UnifiedGEOLocalSEO(db_path="custom_path.db")
```

## 📊 Example Workflow

1. **Analyze existing content:**
   ```bash
   python enhanced_cli.py analyze --file content.txt --city "Philadelphia" --state "PA"
   ```

2. **Optimize content:**
   ```bash
   python enhanced_cli.py optimize --file content.txt --zip-code "19119" --output optimized.txt
   ```

3. **Track rankings:**
   ```bash
   python enhanced_cli.py track --keyword "restaurants" --zip-code "19119" --url "https://yoursite.com"
   ```

4. **Set up monitoring:**
   ```bash
   python enhanced_cli.py monitor --file optimized.txt --locations "Philadelphia,PA" --keywords "restaurants"
   ```

5. **Generate report:**
   ```bash
   python enhanced_cli.py report --format html --days 30 --output report.html
   ```

## 🛠️ Requirements

- Python 3.8+
- OpenAI API key
- See `requirements.txt` for package dependencies

## 📝 Notes

- This tool uses the OpenAI API, which requires API credits
- Different models have different costs and capabilities
- Local SERP checking may be rate-limited by Google
- For production use, consider implementing rate limiting and error handling
- Database grows over time; consider archiving old data

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📄 License

This project is provided as-is for educational and research purposes.

## 🆘 Support

For issues or questions, please open an issue on the repository.

## 🎉 What's New

### Version 2.0 - Unified System
- ✅ Combined GEO + Local SEO
- ✅ Monitoring and tracking database
- ✅ REST API server
- ✅ Enhanced CLI
- ✅ HTML reports and charts
- ✅ Ranking trend analysis
- ✅ Automated monitoring setup
