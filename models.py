from pydantic import BaseModel, Field
from typing import Optional, Literal


class EstimateInput(BaseModel):
    # Job metadata
    job_name: str
    job_notes: Optional[str] = None

    # Roof classification (must match front-end)
    roof_type: Literal[
        "gable",
        "hip",
        "dutch_gable",
        "gambrel",
        "mansard",
        "complex",
    ]
    primary_pitch: Literal[
        "3:12",
        "4:12",
        "5:12",
        "6:12",
        "7:12",
        "8:12",
        "9:12",
        "10:12+",
    ]

    # Area
    total_plan_area_sqft: float = Field(gt=0)

    # Complexity drivers
    valley_count: int = Field(ge=0)
    dormer_count: int = Field(ge=0)
    roof_plane_count: int = Field(ge=1)

    # Linear measurements
    total_eave_length_ft: float = Field(ge=0)
    total_ridge_length_ft: float = Field(ge=0)
    total_rake_length_ft: float = Field(ge=0)
    total_hip_length_ft: Optional[float] = Field(default=0, ge=0)
    total_valley_length_ft: float = Field(ge=0)

    # Overrides (optional)
    override_shingle_waste_pct: Optional[float] = Field(default=None, ge=0, le=25)
    override_underlayment_waste_pct: Optional[float] = Field(default=None, ge=0, le=15)
    override_ice_water_eave_depth_in: Optional[float] = Field(default=None, ge=12, le=48)
    exclude_ice_water_valleys: Optional[bool] = False

