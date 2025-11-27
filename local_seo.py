"""
Local SEO Module with UULE Code Generation and SERP Checking

This module provides tools for local search engine optimization including
UULE code generation, local SERP checking, and location-based search analysis.
"""

import base64
import urllib.parse
import requests
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime
from bs4 import BeautifulSoup
import json


@dataclass
class Location:
    """Represents a geographic location"""
    address: Optional[str] = None
    zip_code: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: str = "United States"
    latitude: Optional[float] = None
    longitude: Optional[float] = None


@dataclass
class LocalSERPRanking:
    """Represents a ranking in local SERP results"""
    position: int
    title: str
    url: str
    snippet: Optional[str] = None
    business_name: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    rating: Optional[float] = None
    reviews_count: Optional[int] = None
    is_local_pack: bool = False


@dataclass
class LocalSERPResult:
    """Complete local SERP result"""
    keyword: str
    location: Location
    uule_code: str
    search_url: str
    timestamp: datetime
    organic_results: List[LocalSERPRanking]
    local_pack_results: List[LocalSERPRanking]
    total_results: int
    search_time_ms: Optional[int] = None


class UULEGenerator:
    """Generates UULE codes for location-based Google searches"""
    
    @staticmethod
    def generate_uule(location: Location) -> str:
        """
        Generate UULE code for a location
        
        UULE format: w+CAIQICIg<base64_encoded_location>
        """
        if location.zip_code:
            location_string = f"{location.zip_code},{location.state},{location.country}"
        elif location.city and location.state:
            location_string = f"{location.city},{location.state},{location.country}"
        elif location.address:
            location_string = location.address
        else:
            raise ValueError("Location must have zip_code, city+state, or address")
        
        # Encode location string
        encoded = base64.b64encode(location_string.encode('utf-8')).decode('utf-8')
        uule = f"w+CAIQICIg{encoded}"
        
        return uule
    
    @staticmethod
    def generate_search_url(keyword: str, location: Location, country_code: str = "US") -> Tuple[str, str]:
        """
        Generate Google search URL with UULE code
        
        Returns:
            Tuple of (UULE code, full search URL)
        """
        uule = UULEGenerator.generate_uule(location)
        
        # Encode keyword
        encoded_keyword = urllib.parse.quote_plus(keyword)
        
        # Build search URL
        search_url = (
            f"https://www.google.com/search?q={encoded_keyword}"
            f"&uule={urllib.parse.quote(uule)}"
            f"&cr=country{country_code}"
        )
        
        return uule, search_url


class LocalSERPChecker:
    """Checks local search engine results pages"""
    
    def __init__(self, user_agent: Optional[str] = None):
        """
        Initialize Local SERP Checker
        
        Args:
            user_agent: Custom user agent string (defaults to Chrome)
        """
        self.user_agent = user_agent or (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": self.user_agent})
    
    def check_local_serp(
        self,
        keyword: str,
        location: Location,
        max_results: int = 10
    ) -> LocalSERPResult:
        """
        Check local SERP for a keyword and location
        
        Args:
            keyword: Search keyword
            location: Target location
            max_results: Maximum number of results to return
            
        Returns:
            LocalSERPResult object
        """
        import time
        start_time = time.time()
        
        # Generate UULE and search URL
        uule, search_url = UULEGenerator.generate_search_url(keyword, location)
        
        # Fetch search results
        try:
            response = self.session.get(search_url, timeout=10)
            response.raise_for_status()
            
            # Parse HTML
            soup = BeautifulSoup(response.text, 'lxml')
            
            # Extract organic results
            organic_results = self._extract_organic_results(soup, max_results)
            
            # Extract local pack results
            local_pack_results = self._extract_local_pack(soup)
            
            search_time = int((time.time() - start_time) * 1000)
            
            return LocalSERPResult(
                keyword=keyword,
                location=location,
                uule_code=uule,
                search_url=search_url,
                timestamp=datetime.now(),
                organic_results=organic_results,
                local_pack_results=local_pack_results,
                total_results=len(organic_results) + len(local_pack_results),
                search_time_ms=search_time
            )
        except requests.RequestException as e:
            raise Exception(f"Failed to fetch SERP results: {e}")
    
    def _extract_organic_results(self, soup: BeautifulSoup, max_results: int) -> List[LocalSERPRanking]:
        """Extract organic search results from HTML"""
        results = []
        
        # Find result containers (Google's structure may vary)
        result_divs = soup.find_all('div', class_='g')[:max_results]
        
        for idx, div in enumerate(result_divs, 1):
            try:
                # Extract title
                title_elem = div.find('h3')
                title = title_elem.get_text() if title_elem else "No title"
                
                # Extract URL
                link_elem = div.find('a')
                url = link_elem.get('href', '') if link_elem else ''
                
                # Extract snippet
                snippet_elem = div.find('span', class_='aCOpRe') or div.find('div', class_='VwiC3b')
                snippet = snippet_elem.get_text() if snippet_elem else None
                
                results.append(LocalSERPRanking(
                    position=idx,
                    title=title,
                    url=url,
                    snippet=snippet
                ))
            except Exception:
                continue
        
        return results
    
    def _extract_local_pack(self, soup: BeautifulSoup) -> List[LocalSERPRanking]:
        """Extract local pack results from HTML"""
        results = []
        
        # Find local pack container
        local_pack = soup.find('div', {'data-ved': True, 'class': lambda x: x and 'local' in x.lower()})
        if not local_pack:
            # Try alternative selectors
            local_pack = soup.find('div', class_='VkpGBb') or soup.find('div', id='rl_ist0')
        
        if local_pack:
            business_divs = local_pack.find_all('div', recursive=False)[:3]
            
            for idx, business in enumerate(business_divs, 1):
                try:
                    # Extract business name
                    name_elem = business.find('div', class_='dbg0pd') or business.find('span', class_='OSrXXb')
                    business_name = name_elem.get_text() if name_elem else "Unknown"
                    
                    # Extract address
                    address_elem = business.find('span', class_='LrzXr') or business.find('span', class_='W4Efsd')
                    address = address_elem.get_text() if address_elem else None
                    
                    # Extract rating
                    rating_elem = business.find('span', class_='BTtC6e')
                    rating = None
                    if rating_elem:
                        rating_text = rating_elem.get_text()
                        try:
                            rating = float(rating_text.split()[0])
                        except:
                            pass
                    
                    # Extract reviews count
                    reviews_elem = business.find('span', class_='hqzQac')
                    reviews_count = None
                    if reviews_elem:
                        reviews_text = reviews_elem.get_text()
                        try:
                            reviews_count = int(reviews_text.replace(',', '').split()[0])
                        except:
                            pass
                    
                    # Extract phone
                    phone_elem = business.find('span', class_='zdqRlf')
                    phone = phone_elem.get_text() if phone_elem else None
                    
                    results.append(LocalSERPRanking(
                        position=idx,
                        title=business_name,
                        url="",  # Local pack doesn't always have URLs
                        business_name=business_name,
                        address=address,
                        phone=phone,
                        rating=rating,
                        reviews_count=reviews_count,
                        is_local_pack=True
                    ))
                except Exception:
                    continue
        
        return results
    
    def batch_check(
        self,
        keywords: List[str],
        location: Location,
        max_results: int = 10
    ) -> List[LocalSERPResult]:
        """Check multiple keywords for the same location"""
        results = []
        for keyword in keywords:
            try:
                result = self.check_local_serp(keyword, location, max_results)
                results.append(result)
            except Exception as e:
                print(f"Error checking keyword '{keyword}': {e}")
                continue
        return results


class LocalSEOAnalyzer:
    """Analyzes local SEO performance"""
    
    def __init__(self, serp_checker: LocalSERPChecker):
        self.serp_checker = serp_checker
    
    def analyze_ranking(
        self,
        keyword: str,
        target_url: str,
        location: Location
    ) -> Dict[str, any]:
        """
        Analyze ranking for a specific URL and keyword
        
        Returns:
            Dictionary with ranking information
        """
        result = self.serp_checker.check_local_serp(keyword, location)
        
        # Find target URL in results
        organic_rank = None
        local_pack_rank = None
        
        for ranking in result.organic_results:
            if target_url in ranking.url:
                organic_rank = ranking.position
                break
        
        for ranking in result.local_pack_results:
            if target_url in ranking.url or target_url in ranking.business_name:
                local_pack_rank = ranking.position
                break
        
        return {
            "keyword": keyword,
            "location": location,
            "target_url": target_url,
            "organic_rank": organic_rank,
            "local_pack_rank": local_pack_rank,
            "total_organic_results": len(result.organic_results),
            "total_local_pack_results": len(result.local_pack_results),
            "timestamp": result.timestamp,
            "is_ranking": organic_rank is not None or local_pack_rank is not None
        }
    
    def compare_locations(
        self,
        keyword: str,
        locations: List[Location]
    ) -> Dict[str, any]:
        """Compare rankings across multiple locations"""
        comparison = {
            "keyword": keyword,
            "locations": [],
            "timestamp": datetime.now()
        }
        
        for location in locations:
            try:
                result = self.serp_checker.check_local_serp(keyword, location)
                comparison["locations"].append({
                    "location": location,
                    "total_results": result.total_results,
                    "organic_count": len(result.organic_results),
                    "local_pack_count": len(result.local_pack_results),
                    "top_3_organic": [
                        {
                            "position": r.position,
                            "title": r.title,
                            "url": r.url
                        }
                        for r in result.organic_results[:3]
                    ]
                })
            except Exception as e:
                comparison["locations"].append({
                    "location": location,
                    "error": str(e)
                })
        
        return comparison


def main():
    """Example usage"""
    print("Local SEO Module - Example Usage\n")
    
    # Create location
    location = Location(
        zip_code="19119",
        city="Philadelphia",
        state="Pennsylvania",
        country="United States"
    )
    
    # Generate UULE
    uule, url = UULEGenerator.generate_search_url("restaurants near me", location)
    print(f"UULE Code: {uule}")
    print(f"Search URL: {url}\n")
    
    # Check SERP
    checker = LocalSERPChecker()
    print("Checking local SERP...")
    result = checker.check_local_serp("restaurants near me", location)
    
    print(f"\nFound {result.total_results} results")
    print(f"\nOrganic Results:")
    for ranking in result.organic_results[:5]:
        print(f"  {ranking.position}. {ranking.title}")
        print(f"     {ranking.url}")
    
    if result.local_pack_results:
        print(f"\nLocal Pack Results:")
        for ranking in result.local_pack_results:
            print(f"  {ranking.position}. {ranking.business_name}")
            if ranking.address:
                print(f"     Address: {ranking.address}")
            if ranking.rating:
                print(f"     Rating: {ranking.rating} ({ranking.reviews_count} reviews)")


if __name__ == "__main__":
    main()

