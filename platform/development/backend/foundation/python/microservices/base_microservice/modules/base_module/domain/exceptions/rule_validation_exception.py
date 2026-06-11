from foundation_domain.exceptions.domain_exception import DomainException


class BusinessRuleValidationException(DomainException):
    """Exception thrown when a rule is violated"""
    
    def __init__(self, rule_name: str, details: str):
        super().__init__(f"Rule '{rule_name}' was violated: {details}")
        self.rule_name = rule_name
        self.details = details