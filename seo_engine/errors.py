"""Engine error types mapped to CLI exit codes."""


class EngineError(Exception):
    exit_code = 5

    def __init__(self, message: str, exit_code: int | None = None) -> None:
        super().__init__(message)
        if exit_code is not None:
            self.exit_code = exit_code


class ConfigError(EngineError):
    exit_code = 2


class ContractError(EngineError):
    exit_code = 2


class PolicyRefusal(EngineError):
    exit_code = 3


class ProviderUnavailable(EngineError):
    exit_code = 4


class ToolFailure(EngineError):
    exit_code = 5
