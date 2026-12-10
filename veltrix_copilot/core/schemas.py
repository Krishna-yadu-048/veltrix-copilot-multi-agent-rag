"""Pydantic models: what the LLM must return (structured output) and what the API speaks."""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class TripRequest(BaseModel):
    destination: str | None = Field(None, description="City to travel to, e.g. 'London'")
    origin: str | None = Field(None, description="City travelling from, if the user said it")
    days: int | None = Field(None, description="Length of the trip in days, if stated")
    budget_usd: float | None = Field(None, description="Total budget in US dollars, if stated")
    start_date: str | None = Field(None, description="Start date as YYYY-MM-DD if the user gave an exact date")


class EmailDraft(BaseModel):
    subject: str = Field(..., description="Short email subject line")
    opening: str = Field(..., description="The main message text, 1-4 sentences")
    closing: str = Field(..., description="1 sentence that closes the email, e.g. asking for approval")


class EventRequest(BaseModel):
    title: str
    date: str | None = Field(None, description="YYYY-MM-DD")
    start_time: str | None = Field(None, description="HH:MM 24-hour")
    duration_minutes: int = 60


class RagAnswer(BaseModel):
    found: bool = Field(..., description="true if the documents contain the answer, false otherwise")
    answer: str = Field("", description="The answer with inline citations like [doc.md#0]; empty if not found")


class Itinerary(BaseModel):
    days: list[str] = Field(..., description="One short line per day, e.g. 'Day 1 (Mon 02 Nov): Arrive and check in.'")


class FollowUpDecision(BaseModel):
    about_saved_trip: bool = Field(..., description="true if the message is about the saved trip")
    confident: bool = Field(..., description="false if the message could reasonably mean something else")


class Source(BaseModel):
    doc_name: str
    chunk_index: int
    snippet: str
    page: int | None = None        # PDF page number (1-based)
    section: str | None = None     # heading the passage sits under (Markdown / Word)
    quote: str = ""                   # the sentence the answer relied on (found in code)
    passage: str = ""                 # the full passage, so the user can check it


class ChatRequest(BaseModel):
    session_id: str = Field(..., pattern=r"^[0-9a-f]{32}$", description="From POST /session")
    message: str = Field(..., min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source] = []
    actions: list[str] = []
    plan: list[str] = []
    timings: dict[str, float] = {}
    ask: str | None = None      # "yes_no" when the answer ends with a yes/no question (the app shows buttons)
    model: str | None = None    # which model answered, e.g. "Groq · openai/gpt-oss-120b"


class LlmChoice(BaseModel):
    """What the Status page sends to switch models. Never a URL or a key: only names from the allowlists."""
    provider: Literal["ollama", "openai", "groq"]
    model: str = Field(..., min_length=1, max_length=100, pattern=r"^[A-Za-z0-9._:/-]+$")


class TripPicks(BaseModel):
    outbound: str | None = Field(None, max_length=120, description="flight_key of the chosen outbound option")
    return_: str | None = Field(None, alias="return", max_length=120)
    hotel: str | None = Field(None, max_length=200)

    model_config = {"populate_by_name": True}


class TripChange(BaseModel):
    """What the Trips page sends: changed inputs and chosen options. Prices are always computed on the server."""
    origin: str | None = Field(None, max_length=60)
    destination: str | None = Field(None, max_length=60)
    start: str | None = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    nights: int | None = Field(None, ge=1, le=14)
    budget_amount: float | None = Field(None, gt=0, le=10_000_000)
    budget_currency: str | None = Field(None, max_length=3)
    no_budget: bool = False
    picks: TripPicks = TripPicks()

    def as_change(self) -> dict:
        d = self.model_dump(exclude={"picks"})
        d["picks"] = {"outbound": self.picks.outbound, "return": self.picks.return_, "hotel": self.picks.hotel}
        return d


class TripApply(TripChange):
    base_updated_at: str = Field(..., max_length=64, description="updated_at from the preview (stale-edit check)")
    email: bool = True
    calendar: bool = True


class ResetRequest(BaseModel):
    confirm: str = Field(..., max_length=20, description='Must be exactly "CONFIRM"')
