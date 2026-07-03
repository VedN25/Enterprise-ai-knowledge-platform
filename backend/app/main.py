"""
FastAPI Application Entry Point

This file initializes the backend application.

Responsibilities:
- Create FastAPI application instance
- Load project configuration
- Define application metadata
- Register base API routes
- Provide health monitoring endpoint

Application Flow:

Client Request
        |
        v
Uvicorn ASGI Server
        |
        v
FastAPI Application (main.py)
        |
        v
API Routes
        |
        v
Service Layer
        |
        v
Database / AI Processing Layer
"""


# Import FastAPI framework
# FastAPI is responsible for:
# - Creating APIs
# - Handling HTTP requests
# - Returning HTTP responses
# - Generating automatic Swagger/OpenAPI documentation
from fastapi import FastAPI


# Import centralized application settings
#
# settings comes from:
# app/core/config.py
#
# Purpose:
# Keep configuration separate from business logic
#
# Example:
# PROJECT_NAME
# VERSION
# DATABASE_URL
# API_KEYS
#
# This improves:
# - Maintainability
# - Security
# - Production deployment
from app.core.config import settings



# --------------------------------------------------
# FastAPI Application Initialization
# --------------------------------------------------
#
# Creates the main application object.
#
# The variable "app" represents the complete
# backend service.
#
# Uvicorn searches for this object when running:
#
# uvicorn app.main:app --reload
#
# Breakdown:
#
# app.main -> app/main.py file
# :app     -> FastAPI object below
#
app = FastAPI(

    # API project name shown in Swagger documentation
    title=settings.PROJECT_NAME,


    # Application version
    # Helps maintain API versions in production
    version=settings.VERSION,


    # Description shown in API documentation
    description="Enterprise AI Platform with RAG and Agents"

)



# --------------------------------------------------
# Root API Endpoint
# --------------------------------------------------
#
# HTTP Method:
# GET
#
# URL:
# /
#
# Example:
# http://localhost:8000/
#
# Request Flow:
#
# Browser
#    |
#    v
# GET /
#    |
#    v
# root()
#    |
#    v
# JSON Response
#
@app.get("/")
def root():

    """
    Default endpoint used to verify that
    the backend application is running.
    """

    return {

        "message": "Enterprise AI Knowledge Platform",

        "version": settings.VERSION,

        "status": "running"

    }



# --------------------------------------------------
# Health Check Endpoint
# --------------------------------------------------
#
# URL:
# /health
#
# Purpose:
# Check application availability.
#
# Used by:
# - Docker
# - Kubernetes
# - Cloud monitoring
# - Load balancers
#
# If this endpoint responds,
# infrastructure knows the service is alive.
#
@app.get("/health")
def health_check():

    """
    Returns current application health status.
    """

    return {

        "status": "healthy"

    }