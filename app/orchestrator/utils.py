"""
Orchestrator utilities for data aggregation and processing
"""
from typing import Dict, Any, List
import asyncio

async def aggregate_data(tasks: List) -> Dict[str, Any]:
    """
    Run multiple API calls concurrently and aggregate results
    Args:
        tasks: List of coroutine tasks to execute
    Returns:
        Dictionary with aggregated results
    """
    results = await asyncio.gather(*tasks, return_exceptions=True)
    
    aggregated = {}
    for i, result in enumerate(results):
        if isinstance(result, Exception):
            aggregated[f"task_{i}"] = {"error": str(result), "status": "failed"}
        else:
            aggregated[f"task_{i}"] = result
    
    return aggregated

def filter_successful_results(data: Dict[str, Any]) -> Dict[str, Any]:
    """Filter out failed API calls from results"""
    return {
        key: value for key, value in data.items()
        if not (isinstance(value, dict) and value.get("status") == "failed")
    }

