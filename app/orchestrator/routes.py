"""
Orchestrator routes - Main AI assistant query endpoint
"""
from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.query_schema import QueryRequest, QueryResponse
from app.auth.utils import get_current_user, authorize_store_access
from app.auth.models import TokenPayload
from app.orchestrator.intent_parser import IntentParser
from app.orchestrator.summarizer import AISummarizer
from app.orchestrator.utils import aggregate_data, filter_successful_results
from app.adapters.university_adapter import UniversityAdapter

router = APIRouter()
intent_parser = IntentParser()
summarizer = AISummarizer()

# Initialize ONLY University adapter
university = UniversityAdapter()

@router.post("/query", response_model=QueryResponse)
async def query_assistant(
    request: QueryRequest,
    current_user: TokenPayload = Depends(get_current_user)
):
    """Main AI assistant endpoint - University only"""
    try:
        # Parse the query
        parsed = intent_parser.parse(request.query)
        
        # Validate store access
        if parsed["store_id"]:
        # ✅ Allow admins full access
           if current_user.role.lower() != "admin":
               if not authorize_store_access(current_user, parsed["store_id"]):
                 raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied to store {parsed['store_id']}"
            )

        else:
            # ✅ Allow admin or head office to skip store ID
            if current_user.role.lower() in ["admin", "headoffice"]:
                parsed["store_id"] = None
            elif current_user.stores:
                parsed["store_id"] = current_user.stores[0]
            else:
              raise HTTPException(
                  status_code=status.HTTP_400_BAD_REQUEST,
                  detail="Please specify a store ID in your query"
        )

        # Build API calls - ONLY UNIVERSITY
        tasks = []
        sources = []
        
        if "training" in parsed["intents"]:
            if parsed.get("category") == "recipes":
                tasks.append(university.get_recipes())
                sources.append("University (Recipes)")
            else:
                tasks.append(university.get_training_modules(parsed["store_id"]))
                sources.append("University (Training)")
        
        # Execute API calls
        raw_data = await aggregate_data(tasks)
        clean_data = filter_successful_results(raw_data)
        
        # Create structured data response
        structured_data = {}
        for i, (key, value) in enumerate(clean_data.items()):
            if i < len(sources):
                structured_data[sources[i]] = value
        
        # Generate AI summary
        summary = summarizer.summarize(structured_data, request.query)
        
        return QueryResponse(
            summary=summary,
            data=structured_data,
            sources=sources
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing query: {str(e)}"
        )