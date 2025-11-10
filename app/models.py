# app/models.py
"""
Learn: Type hints, Pydantic, dataclasses, validation
"""
from pydantic import BaseModel, Field, validator
from typing import Optional, Dict, List
from datetime import datetime
from enum import Enum

class ModelFramework(str, Enum):
    """Learn: Enums for constrained choices"""
    PYTORCH = "pytorch"
    TENSORFLOW = "tensorflow"
    ONNX = "onnx"
    SCIKIT_LEARN = "scikit-learn"

class ModelStatus(str, Enum):
    TRAINING = "training"
    READY = "ready"
    DEPRECATED = "deprecated"
    FAILED = "failed"

class ModelMetadata(BaseModel):
    """
    Learn: Pydantic validation, type hints, Field constraints
    """
    name: str = Field(..., min_length=1, max_length=100)
    version: str = Field(..., pattern=r"^\d+\.\d+\.\d+$")  # Semantic versioning
    framework: ModelFramework
    accuracy: Optional[float] = Field(None, ge=0, le=1)  # Between 0 and 1
    status: ModelStatus = ModelStatus.TRAINING
    description: Optional[str] = None
    tags: List[str] = Field(default_factory=list)
    metrics: Dict[str, float] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    @validator('tags')
    def lowercase_tags(cls, v):
        """Learn: Custom validation"""
        return [tag.lower() for tag in v]
    
    class Config:
        """Pydantic config"""
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }

class ModelResponse(BaseModel):
    """API response wrapper"""
    success: bool
    message: str
    data: Optional[ModelMetadata] = None

class ModelListResponse(BaseModel):
    """List response"""
    success: bool
    count: int
    models: List[ModelMetadata]

if __name__ == "__main__":
    """
    Test the models - run with: python app/models.py
    """
    
    print("=== Testing Pydantic Models ===\n")
    
    # Test 1: Create a valid model
    print("✅ Test 1: Valid model")
    model1 = ModelMetadata(
        name="resnet50",
        version="1.0.0",
        framework=ModelFramework.PYTORCH,
        accuracy=0.945,
        status=ModelStatus.READY,
        tags=["Vision", "Classification"],  # Will be lowercased
        metrics={"f1": 0.93, "precision": 0.95}
    )
    print(f"Created: {model1.name} v{model1.version}")
    print(f"Tags (lowercased): {model1.tags}")
    print(f"Created at: {model1.created_at}\n")
    
    # Test 2: Convert to dictionary
    print("✅ Test 2: Convert to dict")
    model_dict = model1.dict()
    print(f"As dict: {model_dict}\n")
    
    # Test 3: Convert to JSON
    print("✅ Test 3: Convert to JSON")
    model_json = model1.model_dump_json(indent=2)
    print(f"As JSON:\n{model_json}\n")
    
    # Test 4: Create from dictionary
    print("✅ Test 4: Create from dict")
    data = {
        "name": "bert-base",
        "version": "2.0.0",
        "framework": "pytorch",
        "accuracy": 0.89,
        "tags": ["NLP", "BERT"]
    }
    model2 = ModelMetadata(**data)  # ** unpacks dictionary
    print(f"Created from dict: {model2.name}\n")
    
    # Test 5: Validation errors
    print("❌ Test 5: Invalid data (will raise error)")
    try:
        bad_model = ModelMetadata(
            name="test",
            version="invalid-version",  # ❌ Must be X.Y.Z format
            framework="pytorch"
        )
    except Exception as e:
        print(f"Caught validation error: {e}\n")
    
    # Test 6: API Response
    print("✅ Test 6: API Response")
    response = ModelResponse(
        success=True,
        message="Model created successfully",
        data=model1
    )
    print(f"Response:\n{response.model_dump_json(indent=2)}\n")
    
    print("=== All Tests Passed! ===")