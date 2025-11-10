from typing import Dict, Any
import re

class IntentParser:
    """Parse user queries to extract intent and parameters"""
    
    def __init__(self):
        self.intent_patterns = {
            "training": r"(training|learn|course|module|recipe|lesson)",
        }
    
    def parse(self, query: str) -> Dict[str, Any]:
        query_lower = query.lower()
        result = {
            "intents": [],
            "store_id": None,
            "category": None,
            "original_query": query
        }
        
        # Extract intents
        for intent, pattern in self.intent_patterns.items():
            if re.search(pattern, query_lower):
                result["intents"].append(intent)
        
        # Extract store ID
        store_match = re.search(r"store\s*(\d+)", query_lower)
        if store_match:
            result["store_id"] = int(store_match.group(1))
        
        # Extract category
        if "recipe" in query_lower:
            result["category"] = "recipes"
        elif "module" in query_lower or "course" in query_lower:
            result["category"] = "modules"
        
        # Default intent
        if not result["intents"]:
            result["intents"] = ["training"]
        
        return result