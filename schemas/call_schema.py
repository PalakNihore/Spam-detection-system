from pydantic import BaseModel


class CallData(BaseModel):

    caller_number: str
    receiver_number: str
    call_frequency: int
    unique_receivers: int
    spam_reports: int
    avg_call_duration: float
