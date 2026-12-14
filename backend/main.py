
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from typing import Literal

from analyzer import analyze_code
from llm_feedback import generate_feedback
from syntax_validator import validate_syntax

from multilang_feature_extractor import extract_multilang_features
from multilang_complexity_analyzer import analyze_multilang_complexity
from multilang_classifier import classify_multilang_algorithm


app = FastAPI(
    title="CodeMentor API",
    description=(
        "Hybrid static analysis, algorithm classification, "
        "complexity analysis and AI programming feedback system"
    ),
    version="1.3.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CodeRequest(BaseModel):
    code: str
    language: Literal["python", "java", "cpp"] = "python"


@app.get("/")
def root():
    return {
        "message": "CodeMentor API is running",
        "status": "success",
        "version": "1.3.0",
        "supported_languages": ["python", "java", "cpp"],
        "pipeline": [
            "Syntax Validation",
            "Structural Feature Extraction",
            "Algorithm Classification",
            "Complexity Analysis",
            "AI Feedback"
        ]
    }


@app.post("/analyze")
def analyze(request: CodeRequest):

    if not request.code.strip():
        raise HTTPException(
            status_code=400,
            detail="Code input cannot be empty."
        )

    # 1. Syntax validation
    try:
        validation = validate_syntax(
            request.code,
            request.language
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Syntax validation failed: {str(exc)}"
        )

    if not validation["valid"]:
        return {
            "success": False,
            "language": request.language,
            "syntax_validation": validation,
            "analysis": None,
            "ai_feedback": None,
            "ai_feedback_status": "skipped_invalid_syntax",
            "analysis_status": "syntax_validation_failed"
        }

    # 2. Existing Python analysis pipeline
    if request.language == "python":

        try:
            analysis = analyze_code(request.code)

        except Exception as exc:
            raise HTTPException(
                status_code=500,
                detail=f"Python code analysis failed: {str(exc)}"
            )

        ai_feedback = None
        ai_feedback_status = "not_generated"

        try:
            ai_feedback = generate_feedback(
                request.code,
                analysis,
                "python"
            )
            ai_feedback_status = "success"

        except Exception as exc:
            ai_feedback_status = f"unavailable: {str(exc)}"

        return {
            "success": True,
            "language": "python",
            "syntax_validation": validation,
            "analysis": analysis,
            "ai_feedback": ai_feedback,
            "ai_feedback_status": ai_feedback_status,
            "analysis_status": "analysis_success"
        }

    # 3. Java and C++ multilingual analysis
    try:

        feature_result = extract_multilang_features(
            request.code,
            request.language
        )

        if not feature_result.get("success"):
            return {
                "success": False,
                "language": request.language,
                "syntax_validation": validation,
                "analysis": None,
                "feature_extraction": feature_result,
                "ai_feedback": None,
                "ai_feedback_status": "skipped_analysis_failed",
                "analysis_status": "feature_extraction_failed"
            }

        features = feature_result.get("features", {})

        # Algorithm classification
        classification_result = classify_multilang_algorithm(
            request.code,
            features
        )

        # Complexity estimation
        complexity_result = analyze_multilang_complexity(
            request.code,
            request.language
        )

        complexity_analysis = complexity_result.get(
            "analysis", {}
        )

        # Standardized analysis response
        analysis = {
            "language": request.language,

            "algorithm_category": classification_result.get(
                "category", "Unknown"
            ),

            "classification_method": classification_result.get(
                "method", "Rule-based heuristic"
            ),

            "classification_confidence": None,

            "confidence_level": classification_result.get(
                "confidence_level", "Unknown"
            ),

            "classification_reason": classification_result.get(
                "reason", "No classification explanation available."
            ),

            "time_complexity": complexity_analysis.get(
                "time_complexity", "O(unknown)"
            ),

            "complexity_reason": complexity_analysis.get(
                "reason", "Complexity estimation unavailable."
            ),

            "complexity_confidence": complexity_analysis.get(
                "confidence", "Heuristic"
            ),

            "detected_patterns": complexity_analysis.get(
                "detected_patterns", []
            ),

            "detected_issues": complexity_analysis.get(
                "limitations", []
            ),

            "structural_features": features,

            "feature_count": feature_result.get(
                "feature_count", len(features)
            ),

            "node_count": feature_result.get(
                "node_count", 0
            )
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"{request.language.upper()} analysis failed: {str(exc)}"
        )

    # 4. Generate Java/C++ AI feedback
    ai_feedback = None
    ai_feedback_status = "not_generated"

    try:
        ai_feedback = generate_feedback(
            request.code,
            analysis,
            request.language
        )

        ai_feedback_status = "success"

    except Exception as exc:
        ai_feedback_status = f"unavailable: {str(exc)}"

    # 5. Return complete multilingual analysis
    return {
        "success": True,
        "language": request.language,
        "syntax_validation": validation,
        "analysis": analysis,
        "ai_feedback": ai_feedback,
        "ai_feedback_status": ai_feedback_status,
        "analysis_status": "analysis_success",
        "message": (
            f"{request.language.upper()} syntax validation, "
            "structural feature extraction, heuristic algorithm "
            "classification, complexity estimation and AI feedback "
            "pipeline completed."
        )
    }
