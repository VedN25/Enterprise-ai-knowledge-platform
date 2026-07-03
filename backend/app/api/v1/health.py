"""
=========================================================
Health Check API Module
=========================================================

File Location:
app/api/v1/health.py


Purpose:
--------
This module contains health monitoring endpoints for the
backend service.


Why Health APIs are needed:
---------------------------

In production systems, servers need a simple way to check:

1. Is the backend application running?
2. Is the API server responding?
3. Can monitoring tools reach the service?


Examples:

Cloud platforms:
- AWS
- Kubernetes
- Docker
- Load Balancers

regularly call health endpoints.

If health check fails:

Traffic can be stopped from reaching this server.


Example request:

GET /api/v1/health/


Example response:

{
    "status": "healthy",
    "service": "Enterprise AI Knowledge Platform"
}


Architecture Flow:
------------------

Client / Monitoring Tool

        ↓

FastAPI main.py

        ↓

api/v1/router.py

        ↓

health.py

        ↓

JSON Response

=========================================================
"""


# Import APIRouter from FastAPI
#
# APIRouter allows us to create smaller independent
# route modules instead of writing every API inside main.py
#
# Example:
#
# auth.py       -> authentication APIs
# documents.py -> document APIs
# chat.py       -> AI chat APIs
# health.py     -> monitoring APIs

from fastapi import APIRouter



# -------------------------------------------------------
# Create Health Router
# -------------------------------------------------------
#
# router acts like a mini FastAPI application.
#
# Later this router will be connected to the main
# application inside:
#
# app/api/v1/router.py
#
#
# prefix="/health"
#
# Means:
#
# Every endpoint in this file starts with:
#
# /health
#
#
# tags=["Health"]
#
# Used by Swagger documentation.
#
# It groups these APIs under the name "Health"
# when visiting:
#
# http://localhost:8000/docs


router = APIRouter(
    prefix="/health",
    tags=["Health"]
)



# -------------------------------------------------------
# Health Check Endpoint
# -------------------------------------------------------
#
# HTTP Method:
#
# GET
#
#
# Final URL:
#
# /api/v1/health/
#
#
# Explanation:
#
# main.py adds:
#
# /api/v1
#
#
# this router adds:
#
# /health
#
#
# this function adds:
#
# /
#
#
# Final:
#
# /api/v1/health/
#
#
# When a client sends:
#
# GET /api/v1/health/
#
# FastAPI executes:
#
# health_check()


@router.get("/")
def health_check():

    """
    Returns backend health status.


    This endpoint confirms that:

    - FastAPI server is running
    - Application can process requests
    - API routing is working


    Future Improvements:

    Check:

    - Database connection
    - Redis availability
    - Vector database status
    - AI model availability


    Example:

    {
        "status": "healthy",
        "service": "Enterprise AI Knowledge Platform"
    }

    """


    # Return JSON response
    #
    # Python dictionary automatically becomes JSON
    # because FastAPI handles serialization.


    return {

        "status": "healthy",

        "service": "Enterprise AI Knowledge Platform"

    }