import re
from utils.expense_calculator import Calculator
from typing import List
from langchain.tools import tool


def _parse_price(value) -> float:
    """Extract numeric value from a price string like '3500 INR', '$50', '1,200.50 USD', etc."""
    s = str(value).strip()
    # Find all numeric parts (digits, dots, commas) in the string
    match = re.search(r'[\d,]+\.?\d*', s)
    if match:
        return float(match.group().replace(",", ""))
    raise ValueError(f"could not extract a numeric value from: '{s}'")


class CalculatorTool:
    def __init__(self):
        self.calculator = Calculator()
        self.calculator_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        """Setup all tools for the calculator tool"""
        @tool
        def estimate_total_hotel_cost(price_per_night:str, total_days:float) -> float:
            """Calculate total hotel cost"""
            price = _parse_price(price_per_night)
            return self.calculator.multiply(price, float(total_days))
        
        @tool
        def calculate_total_expense(costs: List[float]) -> float:
            """Calculate total expense of the trip given a list of costs."""
            if isinstance(costs, (int, float)):
                return float(costs)
            return self.calculator.calculate_total(*costs)
        
        @tool
        def calculate_daily_expense_budget(total_cost: float, days: int) -> float:
            """Calculate daily expense"""
            return self.calculator.calculate_daily_budget(total_cost, days)
        
        return [estimate_total_hotel_cost, calculate_total_expense, calculate_daily_expense_budget]