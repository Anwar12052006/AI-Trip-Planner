import os
import json
from langchain_tavily import TavilySearch


class TavilyPlaceSearchTool:
    """
    Place search using Tavily.
    Google Places API is completely removed from the runtime path.
    """

    def __init__(self):
        pass

    def _search(self, query: str) -> str:
        """
        Perform a Tavily search and return the best answer.
        """
        try:
            tavily_tool = TavilySearch(
                topic="general",
                include_answer="advanced"
            )

            result = tavily_tool.invoke({
                "query": query
            })

            if isinstance(result, dict):
                answer = result.get("answer")
                if answer:
                    return answer
                return str(result)

            return str(result)

        except Exception as e:
            return f"Tavily search failed: {str(e)}"

    def tavily_search_attractions(self, place: str) -> str:
        """
        Searches for attractions in the specified place.
        """
        query = (
            f"top tourist attractions and sightseeing places "
            f"in and around {place}"
        )
        return self._search(query)

    def tavily_search_restaurants(self, place: str) -> str:
        """
        Searches for restaurants in the specified place.
        """
        query = (
            f"top 10 restaurants, cafes and eateries "
            f"in and around {place}"
        )
        return self._search(query)

    def tavily_search_activity(self, place: str) -> str:
        """
        Searches for popular activities in the specified place.
        """
        query = (
            f"popular tourist activities and things to do "
            f"in and around {place}"
        )
        return self._search(query)

    def tavily_search_transportation(self, place: str) -> str:
        """
        Searches for transportation options in the specified place.
        """
        query = (
            f"available transportation options, public transport, "
            f"metro, buses, taxis and trains in {place}"
        )
        return self._search(query)
