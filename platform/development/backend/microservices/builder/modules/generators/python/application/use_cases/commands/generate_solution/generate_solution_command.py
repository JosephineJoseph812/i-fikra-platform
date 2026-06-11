from dataclasses import dataclass


@dataclass
class GenerateSolutionCommand:
    architecture_id: str
    runtime: str
    output_path: str