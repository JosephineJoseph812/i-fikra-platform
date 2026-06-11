from dataclasses import dataclass


@dataclass
class GenerateSolutionRequest:
    architecture_id: str
    runtime: str
    output_path: str