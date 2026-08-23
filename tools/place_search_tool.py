import requests
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv
from utils.place_info_search import TavilyPlaceSearchTool


class OpenStreetMapPlaceSearchTool:
    """
    Free place search using OpenStreetMap Nominatim.
    No API key is required.
    """

    def __init__(self):
        self.base_url = "https://nominatim.openstreetmap.org/search"
        self.headers = {
            "User-Agent": "AI-Trip-Planner/1.0 (student project)"
        }

    def search(self, query: str, limit: int = 5) -> List[dict]:
        params = {
            "q": query,
            "format": "jsonv2",
            "limit": limit,
            "addressdetails": 1
        }

        response = requests.get(
            self.base_url,
            params=params,
            headers=self.headers,
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    def format_results(self, results: List[dict]) -> str:
        if not results:
            return "No places found."

        formatted = []
        for index, place in enumerate(results, start=1):
            name = place.get("name") or place.get("display_name", "").split(",")[0]
            address = place.get("display_name", "Address unavailable")
            latitude = place.get("lat", "N/A")
            longitude = place.get("lon", "N/A")

            formatted.append(
                f"{index}. {name}\n"
                f"   Address: {address}\n"
                f"   Coordinates: {latitude}, {longitude}"
            )

        return "\n\n".join(formatted)


class PlaceSearchTool:
    def __init__(self):
        load_dotenv()

        # Free OpenStreetMap search
        self.osm_search = OpenStreetMapPlaceSearchTool()

        # Existing Tavily fallback
        self.tavily_search = TavilyPlaceSearchTool()

        self.place_search_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:

        @tool
        def search_attractions(place: str) -> str:
            """Search attractions of a place using OpenStreetMap with Tavily fallback."""
            try:
                query = f"tourist attractions in {place}"
                results = self.osm_search.search(query)
                if results:
                    formatted = self.osm_search.format_results(results)
                    return (
                        f"Following are attractions around {place} "
                        f"found using OpenStreetMap:\n\n{formatted}"
                    )
            except Exception as e:
                pass

            try:
                tavily_result = self.tavily_search.tavily_search_attractions(place)
                return (
                    f"Following are the attractions of {place}:\n{tavily_result}"
                )
            except Exception as tavily_error:
                return (
                    f"Could not search attractions for {place}: {tavily_error}"
                )

        @tool
        def search_restaurants(place: str) -> str:
            """Search restaurants of a place using OpenStreetMap with Tavily fallback."""
            try:
                query = f"restaurants in {place}"
                results = self.osm_search.search(query)
                if results:
                    formatted = self.osm_search.format_results(results)
                    return (
                        f"Following are restaurants around {place} "
                        f"found using OpenStreetMap:\n\n{formatted}"
                    )
            except Exception as e:
                pass

            try:
                tavily_result = self.tavily_search.tavily_search_restaurants(place)
                return (
                    f"Following are restaurants in {place}:\n{tavily_result}"
                )
            except Exception as tavily_error:
                return (
                    f"Could not search restaurants for {place}: {tavily_error}"
                )

        @tool
        def search_activities(place: str) -> str:
            """Search activities in a place using OpenStreetMap with Tavily fallback."""
            try:
                query = f"activities in {place}"
                results = self.osm_search.search(query)
                if results:
                    formatted = self.osm_search.format_results(results)
                    return (
                        f"Following are activities around {place} "
                        f"found using OpenStreetMap:\n\n{formatted}"
                    )
            except Exception as e:
                pass

            try:
                tavily_result = self.tavily_search.tavily_search_activity(place)
                return (
                    f"Following are activities in {place}:\n{tavily_result}"
                )
            except Exception as tavily_error:
                return (
                    f"Could not search activities for {place}: {tavily_error}"
                )

        @tool
        def search_transportation(place: str) -> str:
            """Search transportation options in a place using OpenStreetMap with Tavily fallback."""
            try:
                query = f"transportation in {place}"
                results = self.osm_search.search(query)
                if results:
                    formatted = self.osm_search.format_results(results)
                    return (
                        f"Following are transportation-related places around "
                        f"{place} found using OpenStreetMap:\n\n{formatted}"
                    )
            except Exception as e:
                pass

            try:
                tavily_result = self.tavily_search.tavily_search_transportation(place)
                return (
                    f"Following are transportation options in {place}:\n{tavily_result}"
                )
            except Exception as tavily_error:
                return (
                    f"Could not search transportation for {place}: {tavily_error}"
                )

        return [
            search_attractions,
            search_restaurants,
            search_activities,
            search_transportation
        ]