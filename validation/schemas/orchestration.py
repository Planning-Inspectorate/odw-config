from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr


class OrchestrationDefinition(BaseModel):
    """Schema for an ODW orchestration definition."""

    model_config = ConfigDict(extra="forbid")

    # Fields present in all 165 existing definitions
    Source_ID: StrictInt
    Source_Folder: StrictStr
    Source_Frequency_Folder: StrictStr
    Source_Filename_Format: StrictStr
    Source_Filename_Start: StrictStr
    Expected_Within_Weekdays: StrictInt
    Standardised_Path: StrictStr
    Standardised_Table_Name: StrictStr

    # Fields present only in some definitions
    Standardised_Table_Definition: Optional[StrictStr] = None
    Entity_Name: Optional[StrictStr] = None
    Entity_Primary_Key: Optional[StrictStr] = None
    Harmonised_Incremental_Key: Optional[StrictStr] = None
    Harmonised_NoteBook: Optional[StrictStr] = None
    Harmonised_Table_Name: Optional[StrictStr] = None
    Horizon_Table_Name: Optional[StrictStr] = None
    Incremental: Optional[StrictBool] = None
    Incremental_Key: Optional[StrictStr] = None
    Load_Enable_status: Optional[StrictStr] = None
    odw_curated_table_creation_enabled: Optional[StrictBool] = None
    Source_Sheet_Name: Optional[StrictStr] = None
    Std_To_Hrm_Mapping: Optional[dict[str, Any]] = None


class OrchestrationConfig(BaseModel):
    """Schema for orchestration.json."""

    model_config = ConfigDict(extra="forbid")

    definitions: list[OrchestrationDefinition] = Field(min_length=1)