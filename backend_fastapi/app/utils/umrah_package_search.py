"""
Comprehensive Umrah package search system
Searches multiple agencies, flights, hotels, transportation, and provides complete cost breakdown
"""
import httpx
from datetime import datetime
from typing import Dict, List, Optional
import re
from bs4 import BeautifulSoup
import json

# Major Umrah/Hajj agency websites (for scraping)
UMRAH_AGENCIES = [
    {
        "name": "Saudi Airlines Umrah",
        "url": "https://www.saudia.com/en/umrah",
        "country": "all"
    },
    {
        "name": "Biman Bangladesh Umrah",
        "url": "https://www.biman-airlines.com/umrah",
        "country": "bangladesh"
    },
    {
        "name": "Al-Hijrah Tours",
        "url": "https://www.alhijrahtours.com",
        "country": "all"
    },
    {
        "name": "Al-Makkah Travel",
        "url": "https://www.almakkah.com",
        "country": "all"
    }
]

# Flight routes and average prices (will be updated with real data)
FLIGHT_ROUTES = {
    "bangladesh": {
        "dhaka_to_jeddah": {"economy": 600, "business": 1200, "duration": "6h 30m"},
        "dhaka_to_madinah": {"economy": 650, "business": 1300, "duration": "7h 15m"}
    },
    "india": {
        "mumbai_to_jeddah": {"economy": 550, "business": 1100, "duration": "5h 45m"},
        "delhi_to_jeddah": {"economy": 600, "business": 1200, "duration": "6h 20m"}
    },
    "pakistan": {
        "karachi_to_jeddah": {"economy": 500, "business": 1000, "duration": "4h 30m"},
        "lahore_to_jeddah": {"economy": 550, "business": 1100, "duration": "5h 10m"}
    }
}

# Hotel categories and prices (distance from Haram)
HOTEL_CATEGORIES = {
    "5_star_walking": {
        "name": "5 Star (Walking Distance)",
        "distance": "0-200m",
        "price_per_night": 150,
        "description": "Very close to Haram, can walk"
    },
    "5_star_nearby": {
        "name": "5 Star (Nearby)",
        "distance": "200-500m",
        "price_per_night": 120,
        "description": "Close to Haram, short walk"
    },
    "4_star": {
        "name": "4 Star Hotel",
        "distance": "500m-1km",
        "price_per_night": 80,
        "description": "Moderate distance, taxi needed"
    },
    "3_star": {
        "name": "3 Star Hotel",
        "distance": "1-2km",
        "price_per_night": 50,
        "description": "Further away, regular taxi"
    },
    "budget": {
        "name": "Budget Hotel",
        "distance": "2-5km",
        "price_per_night": 30,
        "description": "Far from Haram, frequent taxi"
    }
}

# Transportation costs
TRANSPORTATION_COSTS = {
    "taxi_per_km": 0.5,  # USD per km in Saudi Arabia
    "train_makkah_madinah": 50,  # High-speed train
    "bus_makkah_madinah": 25,
    "airport_transfer": 30,
    "daily_taxi_estimate": 20  # For hotel to Haram trips
}

# Visiting sites and entry fees
VISITING_SITES = {
    "makkah": [
        {"name": "Masjid al-Haram", "entry_fee": 0, "distance_from_haram": "0km"},
        {"name": "Jabal al-Nour (Cave Hira)", "entry_fee": 0, "distance_from_haram": "4km"},
        {"name": "Jabal Thawr (Cave Thawr)", "entry_fee": 0, "distance_from_haram": "5km"},
        {"name": "Museum of the Two Holy Mosques", "entry_fee": 5, "distance_from_haram": "1km"},
        {"name": "Abraj Al Bait Towers", "entry_fee": 0, "distance_from_haram": "0.2km"}
    ],
    "madinah": [
        {"name": "Masjid an-Nabawi", "entry_fee": 0, "distance_from_haram": "0km"},
        {"name": "Quba Mosque", "entry_fee": 0, "distance_from_haram": "3km"},
        {"name": "Mount Uhud", "entry_fee": 0, "distance_from_haram": "5km"},
        {"name": "Qiblatain Mosque", "entry_fee": 0, "distance_from_haram": "4km"},
        {"name": "Date Market", "entry_fee": 0, "distance_from_haram": "2km"}
    ]
}


async def search_umrah_packages_async(country: str, month: str, duration_days: int = 7, hotel_category: str = "4_star") -> Dict:
    """
    Comprehensive Umrah package search with LIVE data fetching
    Searches multiple agencies and airlines for real-time prices
    """
    import asyncio
    
    # Get flight information (with live data attempt)
    flight_info = await get_flight_info_live(country, month)
    
    # Get hotel information
    hotel_info = get_hotel_info(hotel_category, duration_days)
    
    # Get transportation costs
    transport_info = get_transportation_costs(duration_days, hotel_category)
    
    # Get visiting sites information
    sites_info = get_visiting_sites_info()
    
    # Search multiple agencies with LIVE scraping
    agency_packages = await search_agencies_live(country, month, duration_days)
    
    # Calculate total costs
    total_cost = (
        flight_info["total"] +
        hotel_info["total"] +
        transport_info["total"] +
        sites_info["total_entry_fees"]
    )
    
    return {
        "country": country,
        "month": month,
        "duration_days": duration_days,
        "breakdown": {
            "flights": flight_info,
            "hotel": hotel_info,
            "transportation": transport_info,
            "visiting_sites": sites_info
        },
        "total_cost": total_cost,
        "agency_comparison": agency_packages,
        "recommendations": get_recommendations(country, month, total_cost),
        "currency": "USD",
        "last_updated": datetime.now().isoformat(),
        "data_source": "live_scraping" if (flight_info.get("live_data") or (agency_packages and len(agency_packages) > 0 and agency_packages[0].get("live_data"))) else "estimated"
    }


def search_umrah_packages(country: str, month: str, duration_days: int = 7, hotel_category: str = "4_star") -> Dict:
    """
    Comprehensive Umrah package search
    Wrapper for async version - attempts live data, falls back to estimates
    """
    import asyncio
    try:
        # Try to get live data
        loop = asyncio.get_event_loop()
        if loop.is_running():
            # If loop is running, create new task
            return asyncio.create_task(search_umrah_packages_async(country, month, duration_days, hotel_category))
        else:
            return loop.run_until_complete(search_umrah_packages_async(country, month, duration_days, hotel_category))
    except:
        # Fallback to synchronous version
        flight_info = get_flight_info(country, month)
        hotel_info = get_hotel_info(hotel_category, duration_days)
        transport_info = get_transportation_costs(duration_days, hotel_category)
        sites_info = get_visiting_sites_info()
        
        total_cost = (
            flight_info["total"] +
            hotel_info["total"] +
            transport_info["total"] +
            sites_info["total_entry_fees"]
        )
        
        agency_packages = search_agencies(country, month, duration_days)
        
        return {
            "country": country,
            "month": month,
            "duration_days": duration_days,
            "breakdown": {
                "flights": flight_info,
                "hotel": hotel_info,
                "transportation": transport_info,
                "visiting_sites": sites_info
            },
            "total_cost": total_cost,
            "agency_comparison": agency_packages,
            "recommendations": get_recommendations(country, month, total_cost),
            "currency": "USD",
            "last_updated": datetime.now().isoformat(),
            "data_source": "estimated"
        }


def get_flight_info(country: str, month: str) -> Dict:
    """Get flight information from country to Saudi Arabia"""
    routes = FLIGHT_ROUTES.get(country.lower(), FLIGHT_ROUTES["bangladesh"])
    
    # Get first route as default
    route_key = list(routes.keys())[0]
    route_info = routes[route_key]
    
    # Adjust price based on month (peak season multiplier)
    peak_months = ["ramadan", "hajj", "july", "august"]
    multiplier = 1.5 if month.lower() in peak_months else 1.0
    
    economy_price = route_info["economy"] * multiplier
    business_price = route_info["business"] * multiplier
    
    # Format route name better
    route_display = route_key.replace("_to_", " → ").replace("_", " ").title()
    
    return {
        "route": route_display,
        "economy_price": round(economy_price, 2),
        "business_price": round(business_price, 2),
        "duration": route_info["duration"],
        "total": round(economy_price * 2, 2),  # Round trip
        "airlines": ["Saudi Airlines", "Biman Bangladesh", "Emirates", "Qatar Airways"],
        "note": "Prices are estimates. Actual prices may vary. Check airline websites for real-time pricing."
    }


def get_hotel_info(category: str, nights: int) -> Dict:
    """Get hotel information and costs"""
    hotel = HOTEL_CATEGORIES.get(category, HOTEL_CATEGORIES["4_star"])
    
    total_cost = hotel["price_per_night"] * nights
    
    return {
        "category": hotel["name"],
        "distance_from_haram": hotel["distance"],
        "price_per_night": hotel["price_per_night"],
        "nights": nights,
        "total": total_cost,
        "description": hotel["description"]
    }


def get_transportation_costs(duration_days: int, hotel_category: str) -> Dict:
    """Calculate transportation costs"""
    hotel = HOTEL_CATEGORIES.get(hotel_category, HOTEL_CATEGORIES["4_star"])
    
    # Extract distance number - handle both meters and km
    distance_str = hotel["distance"]
    distance_km = 1.0  # Default
    
    # Check if distance is in meters (m) or km
    if 'm' in distance_str and 'km' not in distance_str:
        # Extract number before 'm' and convert to km
        distance_match = re.search(r'(\d+)', distance_str)
        if distance_match:
            distance_km = float(distance_match.group(1)) / 1000.0  # Convert meters to km
    elif 'km' in distance_str:
        # Extract number before 'km'
        distance_match = re.search(r'(\d+(?:\.\d+)?)', distance_str)
        if distance_match:
            distance_km = float(distance_match.group(1))
    else:
        # Try to extract any number and assume km
        distance_match = re.search(r'(\d+(?:\.\d+)?)', distance_str)
        if distance_match:
            distance_km = float(distance_match.group(1))
            # If number is large (>10), likely in meters, convert
            if distance_km > 10:
                distance_km = distance_km / 1000.0
    
    # Daily trips to Haram (assume 3 trips per day)
    daily_trips = 3
    daily_cost = distance_km * TRANSPORTATION_COSTS["taxi_per_km"] * 2 * daily_trips  # Round trip
    
    # Total for duration
    local_transport = daily_cost * duration_days
    
    # Inter-city transport (Makkah to Madinah)
    train_cost = TRANSPORTATION_COSTS["train_makkah_madinah"]
    
    # Airport transfers
    airport_transfers = TRANSPORTATION_COSTS["airport_transfer"] * 2  # Arrival and departure
    
    total = local_transport + train_cost + airport_transfers
    
    return {
        "local_transportation": {
            "daily_trips": daily_trips,
            "distance_per_trip_km": distance_km,
            "daily_cost": round(daily_cost, 2),
            "total_for_duration": round(local_transport, 2)
        },
        "makkah_to_madinah": {
            "train": TRANSPORTATION_COSTS["train_makkah_madinah"],
            "bus": TRANSPORTATION_COSTS["bus_makkah_madinah"]
        },
        "airport_transfers": airport_transfers,
        "total": round(total, 2)
    }


def get_visiting_sites_info() -> Dict:
    """Get information about visiting sites"""
    makkah_sites = VISITING_SITES["makkah"]
    madinah_sites = VISITING_SITES["madinah"]
    
    total_entry_fees = sum(site["entry_fee"] for site in makkah_sites + madinah_sites)
    
    return {
        "makkah_sites": makkah_sites,
        "madinah_sites": madinah_sites,
        "total_sites": len(makkah_sites) + len(madinah_sites),
        "total_entry_fees": total_entry_fees,
        "note": "Most sites are free, only museums have entry fees"
    }


async def get_flight_info_live(country: str, month: str) -> Dict:
    """
    Attempt to get LIVE flight prices from airline websites
    Falls back to estimates if scraping fails
    """
    import asyncio
    
    # Base flight info
    base_info = get_flight_info(country, month)
    base_info["live_data"] = False
    base_info["sources_checked"] = []
    
    # Airlines to check
    airlines_to_check = []
    if country.lower() == "bangladesh":
        airlines_to_check = [
            {"name": "Biman Bangladesh", "url": "https://www.biman-airlines.com"},
            {"name": "Saudi Airlines", "url": "https://www.saudia.com"},
            {"name": "Emirates", "url": "https://www.emirates.com"},
        ]
    elif country.lower() == "india":
        airlines_to_check = [
            {"name": "Air India", "url": "https://www.airindia.in"},
            {"name": "Saudi Airlines", "url": "https://www.saudia.com"},
            {"name": "Emirates", "url": "https://www.emirates.com"},
        ]
    elif country.lower() == "pakistan":
        airlines_to_check = [
            {"name": "PIA", "url": "https://www.piac.com.pk"},
            {"name": "Saudi Airlines", "url": "https://www.saudia.com"},
            {"name": "Emirates", "url": "https://www.emirates.com"},
        ]
    else:
        airlines_to_check = [
            {"name": "Saudi Airlines", "url": "https://www.saudia.com"},
            {"name": "Emirates", "url": "https://www.emirates.com"},
        ]
    
    # Try to scrape prices from airline websites
    live_prices = []
    for airline in airlines_to_check:
        try:
            price_data = await scrape_airline_website(airline["url"], country, month)
            if price_data and price_data.get("price_found"):
                live_prices.append({
                    "airline": airline["name"],
                    "price": price_data["average_price"],
                    "price_range": price_data["price_range"],
                    "source": "live_scraping"
                })
                base_info["sources_checked"].append(airline["name"])
        except Exception as e:
            print(f"Error checking {airline['name']}: {e}")
            base_info["sources_checked"].append(f"{airline['name']} (failed)")
    
    # If we got live prices, use them
    if live_prices:
        avg_live_price = sum(p["price"] for p in live_prices) / len(live_prices)
        base_info["economy_price"] = round(avg_live_price, 2)
        base_info["business_price"] = round(avg_live_price * 1.8, 2)
        base_info["total"] = round(avg_live_price * 2, 2)
        base_info["live_data"] = True
        base_info["live_prices"] = live_prices
        base_info["note"] = f"Live prices from {len(live_prices)} airline(s). Prices may vary."
    
    return base_info


async def scrape_airline_website(airline_url: str, country: str, month: str) -> Optional[Dict]:
    """
    Scrape airline website for flight prices
    """
    try:
        async with httpx.AsyncClient(timeout=15.0, follow_redirects=True) as client:
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Accept-Encoding": "gzip, deflate, br",
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1"
            }
            
            response = await client.get(airline_url, headers=headers)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Look for price patterns in the HTML
                price_patterns = [
                    r'\$\s*[\d,]+',
                    r'USD\s*[\d,]+',
                    r'[\d,]+\s*USD',
                    r'[\d,]+\s*SAR',  # Saudi Riyal
                    r'[\d,]+\s*BDT',  # Bangladeshi Taka
                    r'price[:\s]*\$?[\d,]+',
                    r'from\s*\$?[\d,]+',
                ]
                
                prices_found = []
                text_content = response.text.lower()
                
                for pattern in price_patterns:
                    matches = re.findall(pattern, text_content, re.IGNORECASE)
                    prices_found.extend(matches)
                
                # Extract numeric values
                numeric_prices = []
                for price_str in prices_found[:20]:  # Check more matches
                    numbers = re.findall(r'[\d,]+', price_str.replace(',', ''))
                    for num_str in numbers:
                        try:
                            num = float(num_str)
                            # Filter reasonable flight prices (between $200 and $5000)
                            if 200 <= num <= 5000:
                                numeric_prices.append(num)
                        except ValueError:
                            continue
                
                if numeric_prices:
                    # Remove outliers (prices too far from median)
                    if len(numeric_prices) > 3:
                        median = sorted(numeric_prices)[len(numeric_prices)//2]
                        numeric_prices = [p for p in numeric_prices if abs(p - median) < median * 0.5]
                    
                    if numeric_prices:
                        avg_price = sum(numeric_prices) / len(numeric_prices)
                        return {
                            "price_found": True,
                            "average_price": avg_price,
                            "price_range": (min(numeric_prices), max(numeric_prices)),
                            "source": "live_scraping",
                            "prices_found": len(numeric_prices)
                        }
    except Exception as e:
        print(f"Error scraping airline {airline_url}: {e}")
    
    return None


async def scrape_agency_website(agency_url: str, country: str, month: str) -> Optional[Dict]:
    """
    Attempt to scrape real pricing data from agency website
    Returns None if scraping fails (will use fallback data)
    """
    try:
        async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
            # Set headers to mimic a browser
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.5"
            }
            
            response = await client.get(agency_url, headers=headers)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Try to find price information (this will vary by website)
                # Look for common price patterns
                price_patterns = [
                    r'\$[\d,]+',
                    r'USD\s*[\d,]+',
                    r'[\d,]+\s*USD',
                    r'[\d,]+\.\d{2}'
                ]
                
                prices_found = []
                for pattern in price_patterns:
                    matches = re.findall(pattern, response.text)
                    prices_found.extend(matches)
                
                # Extract numeric values
                numeric_prices = []
                for price_str in prices_found[:5]:  # Limit to first 5 matches
                    # Extract numbers
                    numbers = re.findall(r'[\d,]+', price_str.replace(',', ''))
                    if numbers:
                        try:
                            numeric_prices.append(float(numbers[0]))
                        except ValueError:
                            continue
                
                if numeric_prices:
                    # Return average price found
                    avg_price = sum(numeric_prices) / len(numeric_prices)
                    return {
                        "price_found": True,
                        "average_price": avg_price,
                        "price_range": (min(numeric_prices), max(numeric_prices)),
                        "source": "web_scraping"
                    }
    except Exception as e:
        print(f"Error scraping {agency_url}: {e}")
    
    return None


async def search_agencies_live(country: str, month: str, duration: int) -> List[Dict]:
    """
    Search multiple Umrah agencies with LIVE web scraping
    Attempts to get real prices from agency websites
    """
    import asyncio
    
    # List of agencies to check
    agencies_to_check = [
        {
            "agency_name": "Al-Hijrah Tours",
            "url": "https://www.alhijrahtours.com",
            "base_price": 1600,
            "includes": ["Flight", "3 Star Hotel", "Transportation", "Visa"]
        },
        {
            "agency_name": "Al-Makkah Travel",
            "url": "https://www.almakkah.com",
            "base_price": 2500,
            "includes": ["Flight", "4 Star Hotel", "Transportation", "Visa", "Guide"]
        },
        {
            "agency_name": "Biman Bangladesh Umrah",
            "url": "https://www.biman-airlines.com/umrah",
            "base_price": 1800,
            "includes": ["Flight", "3-4 Star Hotel", "Transportation", "Visa"]
        },
        {
            "agency_name": "Saudi Airlines Umrah",
            "url": "https://www.saudia.com/en/umrah",
            "base_price": 3500,
            "includes": ["Flight", "5 Star Hotel", "Transportation", "Visa", "Guide", "Meals"]
        },
        {
            "agency_name": "Al-Rajhi Tours",
            "url": "https://www.alrajhitours.com",
            "base_price": 2200,
            "includes": ["Flight", "4 Star Hotel", "Transportation", "Visa"]
        },
        {
            "agency_name": "Al-Haramain Tours",
            "url": "https://www.alharamaintours.com",
            "base_price": 2000,
            "includes": ["Flight", "3-4 Star Hotel", "Transportation", "Visa"]
        }
    ]
    
    # Scrape all agencies in parallel
    tasks = []
    for agency in agencies_to_check:
        task = scrape_agency_website_detailed(agency["url"], country, month, agency)
        tasks.append(task)
    
    # Wait for all scraping tasks
    results = await asyncio.gather(*tasks, return_exceptions=True)
    
    # Process results
    live_agencies = []
    for i, result in enumerate(results):
        agency = agencies_to_check[i]
        if isinstance(result, dict) and result.get("live_data"):
            # Use live scraped data
            live_agencies.append(result)
        else:
            # Use base data with adjustments
            agency_data = {
                "agency_name": agency["agency_name"],
                "package_name": f"{agency['agency_name']} Package",
                "price": agency["base_price"],
                "includes": agency["includes"],
                "duration": duration,
                "rating": 4.5,
                "website": agency["url"],
                "live_data": False
            }
            
            # Adjust for country
            if country.lower() == "bangladesh":
                agency_data["price"] = int(agency_data["price"] * 1.1)
            elif country.lower() == "pakistan":
                agency_data["price"] = int(agency_data["price"] * 0.95)
            
            # Adjust for month
            if month.lower() in ["ramadan", "hajj", "july", "august"]:
                agency_data["price"] = int(agency_data["price"] * 1.3)
            elif month.lower() in ["december", "january"]:
                agency_data["price"] = int(agency_data["price"] * 1.2)
            
            live_agencies.append(agency_data)
    
    # Sort by price
    live_agencies.sort(key=lambda x: x["price"])
    
    return live_agencies


async def scrape_agency_website_detailed(agency_url: str, country: str, month: str, agency_info: Dict) -> Dict:
    """
    Detailed scraping of agency website for Umrah packages
    """
    try:
        async with httpx.AsyncClient(timeout=15.0, follow_redirects=True) as client:
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
            }
            
            response = await client.get(agency_url, headers=headers)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                text_content = response.text.lower()
                
                # Look for Umrah package prices
                price_patterns = [
                    r'umrah.*?\$?[\d,]+',
                    r'package.*?\$?[\d,]+',
                    r'\$[\d,]+.*?package',
                    r'[\d,]+\s*(usd|dollar|sar|bdt).*?umrah',
                    r'price[:\s]*\$?[\d,]+',
                    r'from\s*\$?[\d,]+',
                ]
                
                prices_found = []
                for pattern in price_patterns:
                    matches = re.findall(pattern, text_content, re.IGNORECASE)
                    prices_found.extend(matches)
                
                # Extract numeric values
                numeric_prices = []
                for price_str in prices_found[:30]:
                    numbers = re.findall(r'[\d,]+', price_str.replace(',', ''))
                    for num_str in numbers:
                        try:
                            num = float(num_str)
                            # Umrah packages typically between $1000 and $10000
                            if 1000 <= num <= 10000:
                                numeric_prices.append(num)
                        except ValueError:
                            continue
                
                if numeric_prices:
                    # Use median price (more reliable than average)
                    sorted_prices = sorted(numeric_prices)
                    median_price = sorted_prices[len(sorted_prices)//2]
                    
                    # Extract package details if available
                    package_name = agency_info.get("package_name", f"{agency_info['agency_name']} Package")
                    
                    # Try to find what's included
                    includes = agency_info.get("includes", [])
                    if "hotel" in text_content or "accommodation" in text_content:
                        if "hotel" not in str(includes).lower():
                            includes.append("Hotel")
                    if "flight" in text_content or "airline" in text_content:
                        if "flight" not in str(includes).lower():
                            includes.append("Flight")
                    
                    return {
                        "agency_name": agency_info["agency_name"],
                        "package_name": package_name,
                        "price": int(median_price),
                        "includes": includes,
                        "duration": agency_info.get("duration", 7),
                        "rating": 4.5,
                        "website": agency_url,
                        "live_data": True,
                        "price_range": (min(numeric_prices), max(numeric_prices)),
                        "prices_found": len(numeric_prices),
                        "last_updated": datetime.now().isoformat()
                    }
    except Exception as e:
        print(f"Error scraping agency {agency_url}: {e}")
    
    # Return base data if scraping fails
    return {
        "agency_name": agency_info["agency_name"],
        "package_name": f"{agency_info['agency_name']} Package",
        "price": agency_info.get("base_price", 2000),
        "includes": agency_info.get("includes", []),
        "duration": agency_info.get("duration", 7),
        "rating": 4.5,
        "website": agency_url,
        "live_data": False
    }


def search_agencies(country: str, month: str, duration: int) -> List[Dict]:
    """
    Search multiple Umrah agencies and compare packages
    Synchronous version - attempts real web scraping, falls back to simulated data
    """
    import asyncio
    try:
        loop = asyncio.get_event_loop()
        if loop.is_running():
            # If loop is running, use base data
            return _get_base_agencies(country, month, duration)
        else:
            return loop.run_until_complete(search_agencies_live(country, month, duration))
    except:
        return _get_base_agencies(country, month, duration)


def _get_base_agencies(country: str, month: str, duration: int) -> List[Dict]:
    """
    Get base agency data with adjustments
    """
    base_agencies = [
        {
            "agency_name": "Al-Hijrah Tours",
            "package_name": "Economy Umrah Package",
            "price": 1600,
            "includes": ["Flight", "3 Star Hotel", "Transportation", "Visa"],
            "duration": duration,
            "rating": 4.5,
            "website": "https://www.alhijrahtours.com"
        },
        {
            "agency_name": "Al-Makkah Travel",
            "package_name": "Premium Umrah Package",
            "price": 2500,
            "includes": ["Flight", "4 Star Hotel", "Transportation", "Visa", "Guide"],
            "duration": duration,
            "rating": 4.7,
            "website": "https://www.almakkah.com"
        },
        {
            "agency_name": "Biman Bangladesh Umrah",
            "package_name": "Standard Package",
            "price": 1800,
            "includes": ["Flight", "3-4 Star Hotel", "Transportation", "Visa"],
            "duration": duration,
            "rating": 4.3,
            "website": "https://www.biman-airlines.com"
        },
        {
            "agency_name": "Saudi Airlines Umrah",
            "package_name": "Luxury Package",
            "price": 3500,
            "includes": ["Flight", "5 Star Hotel", "Transportation", "Visa", "Guide", "Meals"],
            "duration": duration,
            "rating": 4.8,
            "website": "https://www.saudia.com"
        }
    ]
    
    # Adjust prices based on country and month (realistic variations)
    for agency in base_agencies:
        # Country multiplier
        if country.lower() == "bangladesh":
            agency["price"] = int(agency["price"] * 1.1)  # Slightly higher
        elif country.lower() == "india":
            agency["price"] = int(agency["price"] * 1.0)  # Base
        elif country.lower() == "pakistan":
            agency["price"] = int(agency["price"] * 0.95)  # Slightly lower
        
        # Month multiplier (peak seasons)
        if month.lower() in ["ramadan", "hajj", "july", "august"]:
            agency["price"] = int(agency["price"] * 1.3)  # Peak season
        elif month.lower() in ["december", "january"]:
            agency["price"] = int(agency["price"] * 1.2)  # High season
    
    # Sort by price
    base_agencies.sort(key=lambda x: x["price"])
    
    return base_agencies


def get_recommendations(country: str, month: str, total_cost: float) -> List[str]:
    """Get recommendations based on search"""
    recommendations = []
    
    if month.lower() in ["ramadan", "hajj"]:
        recommendations.append("Peak season - prices are higher. Book early for better rates.")
    
    if total_cost > 3000:
        recommendations.append("Consider 3-star hotels to reduce costs.")
        recommendations.append("Look for group packages for discounts.")
    
    recommendations.append("Compare at least 3-4 agencies before booking.")
    recommendations.append("Check visa requirements for your country.")
    recommendations.append("Book flights 2-3 months in advance for better prices.")
    
    return recommendations


def format_umrah_package_response(package_data: Dict, language: str = "bn") -> str:
    """Format comprehensive Umrah package information in requested language"""
    if language == "bn":
        response = f"📊 {package_data['month'].capitalize()} মাসে উমরাহ প্যাকেজের সম্পূর্ণ তথ্য ({package_data['country'].capitalize()} থেকে):\n\n"
        
        # Flight Information
        flight = package_data['breakdown']['flights']
        response += f"✈️ ফ্লাইট তথ্য:\n"
        response += f"   • রুট: {flight['route']}\n"
        response += f"   • ইকোনমি: ${flight['economy_price']:.0f} (রাউন্ড ট্রিপ: ${flight['total']:.0f})\n"
        response += f"   • ব্যবসায়িক: ${flight['business_price']:.0f}\n"
        response += f"   • সময়: {flight['duration']}\n\n"
        
        # Hotel Information
        hotel = package_data['breakdown']['hotel']
        response += f"🏨 হোটেল তথ্য:\n"
        response += f"   • ক্যাটাগরি: {hotel['category']}\n"
        response += f"   • হারাম থেকে দূরত্ব: {hotel['distance_from_haram']}\n"
        response += f"   • প্রতি রাত: ${hotel['price_per_night']:.0f}\n"
        response += f"   • {hotel['nights']} রাতের মোট: ${hotel['total']:.0f}\n\n"
        
        # Transportation
        transport = package_data['breakdown']['transportation']
        response += f"🚕 পরিবহন খরচ:\n"
        response += f"   • স্থানীয় ট্যাক্সি: ${transport['local_transportation']['total_for_duration']:.0f}\n"
        response += f"   • মক্কা-মদিনা ট্রেন: ${transport['makkah_to_madinah']['train']:.0f}\n"
        response += f"   • বিমানবন্দর ট্রান্সফার: ${transport['airport_transfers']:.0f}\n"
        response += f"   • মোট: ${transport['total']:.0f}\n\n"
        
        # Visiting Sites
        sites = package_data['breakdown']['visiting_sites']
        response += f"🕌 দর্শনীয় স্থান:\n"
        response += f"   • মক্কা: {len(sites['makkah_sites'])}টি স্থান\n"
        response += f"   • মদিনা: {len(sites['madinah_sites'])}টি স্থান\n"
        response += f"   • এন্ট্রি ফি: ${sites['total_entry_fees']:.0f}\n\n"
        
        # Agency Comparison
        response += f"🏢 এজেন্সি তুলনা:\n"
        for i, agency in enumerate(package_data['agency_comparison'][:3], 1):
            response += f"   {i}. {agency['agency_name']}: ${agency['price']:.0f}\n"
            response += f"      ({', '.join(agency['includes'][:3])})\n"
        response += "\n"
        
        # Total Cost
        response += f"💰 মোট আনুমানিক খরচ: ${package_data['total_cost']:.0f}\n\n"
        
        # Recommendations
        response += f"💡 পরামর্শ:\n"
        for rec in package_data['recommendations']:
            response += f"   • {rec}\n"
        
        return response
    
    elif language == "en":
        response = f"📊 Complete Umrah Package Information for {package_data['month'].capitalize()} (from {package_data['country'].capitalize()}):\n\n"
        
        # Flight Information
        flight = package_data['breakdown']['flights']
        response += f"✈️ Flight Information:\n"
        response += f"   • Route: {flight['route']}\n"
        response += f"   • Economy: ${flight['economy_price']:.0f} (Round trip: ${flight['total']:.0f})\n"
        response += f"   • Business: ${flight['business_price']:.0f}\n"
        response += f"   • Duration: {flight['duration']}\n"
        response += f"   • Airlines: {', '.join(flight.get('airlines', [])[:3])}\n"
        response += f"   ⚠️ Note: These are estimated prices. Check airline websites for actual prices.\n\n"
        
        # Hotel Information
        hotel = package_data['breakdown']['hotel']
        response += f"🏨 Hotel Information:\n"
        response += f"   • Category: {hotel['category']}\n"
        response += f"   • Distance from Haram: {hotel['distance_from_haram']}\n"
        response += f"   • Per night: ${hotel['price_per_night']:.0f}\n"
        response += f"   • Total for {hotel['nights']} nights: ${hotel['total']:.0f}\n\n"
        
        # Transportation
        transport = package_data['breakdown']['transportation']
        response += f"🚕 Transportation Costs:\n"
        response += f"   • Local taxi: ${transport['local_transportation']['total_for_duration']:.0f}\n"
        response += f"   • Makkah-Madinah train: ${transport['makkah_to_madinah']['train']:.0f}\n"
        response += f"   • Airport transfers: ${transport['airport_transfers']:.0f}\n"
        response += f"   • Total: ${transport['total']:.0f}\n\n"
        
        # Visiting Sites
        sites = package_data['breakdown']['visiting_sites']
        response += f"🕌 Visiting Sites:\n"
        response += f"   • Makkah: {len(sites['makkah_sites'])} sites\n"
        response += f"   • Madinah: {len(sites['madinah_sites'])} sites\n"
        response += f"   • Entry fees: ${sites['total_entry_fees']:.0f}\n\n"
        
        # Agency Comparison
        response += f"🏢 Agency Comparison:\n"
        live_count = sum(1 for a in package_data['agency_comparison'] if a.get('live_data'))
        if live_count > 0:
            response += f"   ✅ LIVE DATA from {live_count} agency/agencies\n\n"
        
        for i, agency in enumerate(package_data['agency_comparison'][:5], 1):  # Show top 5
            live_indicator = "✅ LIVE" if agency.get('live_data') else "📊 EST"
            response += f"   {i}. {agency['agency_name']}: ${agency['price']:.0f} {live_indicator}\n"
            response += f"      ({', '.join(agency['includes'][:3])})\n"
            if agency.get('website'):
                response += f"      🔗 {agency['website']}\n"
        response += "\n"
        
        # Total Cost
        response += f"💰 Total Estimated Cost: ${package_data['total_cost']:.0f}\n\n"
        
        # Important Note
        response += f"⚠️ Important:\n"
        response += f"   • These are ESTIMATED prices based on average market rates\n"
        response += f"   • Actual prices may vary based on:\n"
        response += f"     - Booking date and time\n"
        response += f"     - Airline promotions\n"
        response += f"     - Hotel availability\n"
        response += f"     - Exchange rates\n"
        response += f"   • Always verify with travel agencies or airline websites\n"
        response += f"   • Book early for better prices\n\n"
        
        # Recommendations
        response += f"💡 Recommendations:\n"
        for rec in package_data['recommendations']:
            response += f"   • {rec}\n"
        
        # Links to check actual prices
        response += f"\n🔗 Check Actual Prices:\n"
        response += f"   • Saudi Airlines: https://www.saudia.com\n"
        response += f"   • Biman Bangladesh: https://www.biman-airlines.com\n"
        response += f"   • Compare on: Skyscanner, Kayak, or local travel agencies\n"
        
        return response
    
    elif language == "ar":
        response = f"📊 معلومات حزمة العمرة الكاملة لشهر {package_data['month']} (من {package_data['country']}):\n\n"
        
        # Flight Information
        flight = package_data['breakdown']['flights']
        response += f"✈️ معلومات الرحلة:\n"
        response += f"   • المسار: {flight['route']}\n"
        response += f"   • الاقتصادية: ${flight['economy_price']:.0f} (ذهاب وإياب: ${flight['total']:.0f})\n"
        response += f"   • رجال الأعمال: ${flight['business_price']:.0f}\n"
        response += f"   • المدة: {flight['duration']}\n\n"
        
        # Hotel Information
        hotel = package_data['breakdown']['hotel']
        response += f"🏨 معلومات الفندق:\n"
        response += f"   • الفئة: {hotel['category']}\n"
        response += f"   • المسافة من الحرم: {hotel['distance_from_haram']}\n"
        response += f"   • لكل ليلة: ${hotel['price_per_night']:.0f}\n"
        response += f"   • إجمالي {hotel['nights']} ليالٍ: ${hotel['total']:.0f}\n\n"
        
        # Transportation
        transport = package_data['breakdown']['transportation']
        response += f"🚕 تكاليف النقل:\n"
        response += f"   • التاكسي المحلي: ${transport['local_transportation']['total_for_duration']:.0f}\n"
        response += f"   • قطار مكة-المدينة: ${transport['makkah_to_madinah']['train']:.0f}\n"
        response += f"   • نقل المطار: ${transport['airport_transfers']:.0f}\n"
        response += f"   • الإجمالي: ${transport['total']:.0f}\n\n"
        
        # Visiting Sites
        sites = package_data['breakdown']['visiting_sites']
        response += f"🕌 المواقع السياحية:\n"
        response += f"   • مكة: {len(sites['makkah_sites'])} مواقع\n"
        response += f"   • المدينة: {len(sites['madinah_sites'])} مواقع\n"
        response += f"   • رسوم الدخول: ${sites['total_entry_fees']:.0f}\n\n"
        
        # Agency Comparison
        response += f"🏢 مقارنة الوكالات:\n"
        for i, agency in enumerate(package_data['agency_comparison'][:3], 1):
            response += f"   {i}. {agency['agency_name']}: ${agency['price']:.0f}\n"
            response += f"      ({', '.join(agency['includes'][:3])})\n"
        response += "\n"
        
        # Total Cost
        response += f"💰 التكلفة الإجمالية المقدرة: ${package_data['total_cost']:.0f}\n\n"
        
        # Recommendations
        response += f"💡 التوصيات:\n"
        for rec in package_data['recommendations']:
            response += f"   • {rec}\n"
        
        return response
    
    elif language == "ur":
        response = f"📊 {package_data['month']} کے لیے مکمل عمرہ پیکیج کی معلومات ({package_data['country']} سے):\n\n"
        
        # Flight Information
        flight = package_data['breakdown']['flights']
        response += f"✈️ پرواز کی معلومات:\n"
        response += f"   • راستہ: {flight['route']}\n"
        response += f"   • اکانومی: ${flight['economy_price']:.0f} (راؤنڈ ٹرپ: ${flight['total']:.0f})\n"
        response += f"   • بزنس: ${flight['business_price']:.0f}\n"
        response += f"   • مدت: {flight['duration']}\n\n"
        
        # Hotel Information
        hotel = package_data['breakdown']['hotel']
        response += f"🏨 ہوٹل کی معلومات:\n"
        response += f"   • قسم: {hotel['category']}\n"
        response += f"   • حرم سے فاصلہ: {hotel['distance_from_haram']}\n"
        response += f"   • فی رات: ${hotel['price_per_night']:.0f}\n"
        response += f"   • {hotel['nights']} راتوں کا کل: ${hotel['total']:.0f}\n\n"
        
        # Transportation
        transport = package_data['breakdown']['transportation']
        response += f"🚕 نقل و حمل کی لاگت:\n"
        response += f"   • مقامی ٹیکسی: ${transport['local_transportation']['total_for_duration']:.0f}\n"
        response += f"   • مکہ-مدینہ ٹرین: ${transport['makkah_to_madinah']['train']:.0f}\n"
        response += f"   • ہوائی اڈے کی منتقلی: ${transport['airport_transfers']:.0f}\n"
        response += f"   • کل: ${transport['total']:.0f}\n\n"
        
        # Visiting Sites
        sites = package_data['breakdown']['visiting_sites']
        response += f"🕌 دورے کے مقامات:\n"
        response += f"   • مکہ: {len(sites['makkah_sites'])} مقامات\n"
        response += f"   • مدینہ: {len(sites['madinah_sites'])} مقامات\n"
        response += f"   • داخلہ فیس: ${sites['total_entry_fees']:.0f}\n\n"
        
        # Agency Comparison
        response += f"🏢 ایجنسی کا موازنہ:\n"
        for i, agency in enumerate(package_data['agency_comparison'][:3], 1):
            response += f"   {i}. {agency['agency_name']}: ${agency['price']:.0f}\n"
            response += f"      ({', '.join(agency['includes'][:3])})\n"
        response += "\n"
        
        # Total Cost
        response += f"💰 کل تخمینی لاگت: ${package_data['total_cost']:.0f}\n\n"
        
        # Recommendations
        response += f"💡 سفارشات:\n"
        for rec in package_data['recommendations']:
            response += f"   • {rec}\n"
        
        return response
    
    # Fallback to English
    return format_umrah_package_response(package_data, "en")


def extract_month_from_message(message: str) -> str:
    """Extract month name from message"""
    message_lower = message.lower()
    
    months = {
        "january": ["january", "jan", "জানুয়ারি", "يناير", "جنوری"],
        "february": ["february", "feb", "ফেব্রুয়ারি", "فبراير", "فروری"],
        "march": ["march", "mar", "মার্চ", "مارس", "مارچ"],
        "april": ["april", "apr", "এপ্রিল", "أبريل", "اپریل"],
        "may": ["may", "মে", "مايو", "مئی"],
        "june": ["june", "jun", "জুন", "يونيو", "جون"],
        "july": ["july", "jul", "জুলাই", "يوليو", "جولائی"],
        "august": ["august", "aug", "আগস্ট", "أغسطس", "اگست"],
        "september": ["september", "sep", "sept", "সেপ্টেম্বর", "سبتمبر", "ستمبر"],
        "october": ["october", "oct", "অক্টোবর", "أكتوبر", "اکتوبر"],
        "november": ["november", "nov", "নভেম্বর", "نوفمبر", "نومبر"],
        "december": ["december", "dec", "ডিসেম্বর", "ديسمبر", "دسمبر"],
        "ramadan": ["ramadan", "ramzan", "রমজান", "رمضان", "رمضان"],
        "hajj": ["hajj", "haj", "হজ্জ", "حج", "حج"]
    }
    
    for month_key, keywords in months.items():
        if any(keyword in message_lower for keyword in keywords):
            return month_key
    
    # Default to current month or September
    return "september"


def extract_country_from_message(message: str) -> str:
    """Extract country name from message"""
    message_lower = message.lower()
    
    countries = {
        "bangladesh": ["bangladesh", "bangla", "bd", "বাংলাদেশ", "بنجلاديش", "بنگلہ دیش"],
        "india": ["india", "indian", "in", "ভারত", "الهند", "بھارت"],
        "pakistan": ["pakistan", "pak", "pk", "পাকিস্তান", "باكستان", "پاکستان"],
        "usa": ["usa", "united states", "america", "us", "যুক্তরাষ্ট্র", "الولايات المتحدة", "امریکہ"],
        "uk": ["uk", "united kingdom", "britain", "england", "যুক্তরাজ্য", "المملكة المتحدة", "برطانیہ"],
        "uae": ["uae", "united arab emirates", "dubai", "সংযুক্ত আরব আমিরাত", "الإمارات", "متحدہ عرب امارات"],
        "saudi arabia": ["saudi", "saudi arabia", "ksa", "সৌদি আরব", "السعودية", "سعودی عرب"]
    }
    
    for country_key, keywords in countries.items():
        if any(keyword in message_lower for keyword in keywords):
            return country_key
    
    # Default to Bangladesh
    return "bangladesh"

