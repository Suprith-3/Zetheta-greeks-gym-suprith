from pydantic import BaseModel, Field
from typing import Literal

class OptionInput(BaseModel):
    """
    Defines the valid input parameters for an option pricing request.
    Validations (gt=0, ge=0) ensure math safety.
    """
    S: float = Field(
        ..., 
        gt=0, 
        description="Spot Price: Current price of the underlying asset. Must be positive."
    )
    K: float = Field(
        ..., 
        gt=0, 
        description="Strike Price: The price at which the option can be exercised. Must be positive."
    )
    T: float = Field(
        ..., 
        gt=0, 
        description="Time to Expiry: Time in years (e.g., 0.5 for 6 months). Must be positive."
    )
    r: float = Field(
        ..., 
        ge=0, 
        description="Risk-free Rate: Annualized interest rate as a decimal (e.g., 0.05 for 5%)."
    )
    v: float = Field(
        ..., 
        gt=0, 
        description="Volatility: Standard deviation of the asset's returns (e.g., 0.20 for 20%)."
    )
    type: Literal['call', 'put'] = Field(
        ..., 
        description="Option Type: Must be strictly 'call' or 'put'."
    )

    class Config:
        json_schema_extra = {
            "example": {
                "S": 100.0,
                "K": 100.0,
                "T": 1.0,
                "r": 0.05,
                "v": 0.20,
                "type": "call"
            }
        }

class GreeksOutput(BaseModel):
    """
    Defines the structure of the API response.
    """
    price: float
    delta: float
    gamma: float
    vega: float
    theta: float
    rho: float