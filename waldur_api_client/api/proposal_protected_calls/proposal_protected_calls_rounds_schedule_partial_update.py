from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.patched_round_step_schedule_update_request import PatchedRoundStepScheduleUpdateRequest
from ...models.round_schedule import RoundSchedule
from ...types import Response


def _get_kwargs(
    uuid: str,
    obj_uuid: str,
    *,
    body: PatchedRoundStepScheduleUpdateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": f"/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/schedule/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> RoundSchedule:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = RoundSchedule.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[RoundSchedule]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: PatchedRoundStepScheduleUpdateRequest,
) -> Response[RoundSchedule]:
    """Set a step's fixed due date or its duration in this round, or clear either (null) to fall back to
    the next source. Proposals at the step get the new deadline at once and their reminders are sent
    again; later steps take it into account when they start. Returns the round's schedule.

    Args:
        uuid (str):
        obj_uuid (str):
        body (PatchedRoundStepScheduleUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RoundSchedule]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        obj_uuid=obj_uuid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: PatchedRoundStepScheduleUpdateRequest,
) -> RoundSchedule:
    """Set a step's fixed due date or its duration in this round, or clear either (null) to fall back to
    the next source. Proposals at the step get the new deadline at once and their reminders are sent
    again; later steps take it into account when they start. Returns the round's schedule.

    Args:
        uuid (str):
        obj_uuid (str):
        body (PatchedRoundStepScheduleUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RoundSchedule
    """

    return sync_detailed(
        uuid=uuid,
        obj_uuid=obj_uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: PatchedRoundStepScheduleUpdateRequest,
) -> Response[RoundSchedule]:
    """Set a step's fixed due date or its duration in this round, or clear either (null) to fall back to
    the next source. Proposals at the step get the new deadline at once and their reminders are sent
    again; later steps take it into account when they start. Returns the round's schedule.

    Args:
        uuid (str):
        obj_uuid (str):
        body (PatchedRoundStepScheduleUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RoundSchedule]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        obj_uuid=obj_uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: PatchedRoundStepScheduleUpdateRequest,
) -> RoundSchedule:
    """Set a step's fixed due date or its duration in this round, or clear either (null) to fall back to
    the next source. Proposals at the step get the new deadline at once and their reminders are sent
    again; later steps take it into account when they start. Returns the round's schedule.

    Args:
        uuid (str):
        obj_uuid (str):
        body (PatchedRoundStepScheduleUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RoundSchedule
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            obj_uuid=obj_uuid,
            client=client,
            body=body,
        )
    ).parsed
