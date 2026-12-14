from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ..core import Unknown, WebhookRequest, decode_json
from ..models.watchlist_webhook_event import WatchlistWebhookEvent

CompabaseEventPayload: TypeAlias = Annotated[WatchlistWebhookEvent | Unknown, Field(union_mode="left_to_right")]


def parse_webhook_event(request: WebhookRequest) -> CompabaseEventPayload:
    return decode_json[CompabaseEventPayload](request.body)
