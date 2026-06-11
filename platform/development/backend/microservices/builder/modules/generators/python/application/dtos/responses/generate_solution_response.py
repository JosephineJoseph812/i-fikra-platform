from dataclasses import dataclass


@dataclass
class GenerateSolutionResponse:
    success: bool
    output_path: str
    message: str