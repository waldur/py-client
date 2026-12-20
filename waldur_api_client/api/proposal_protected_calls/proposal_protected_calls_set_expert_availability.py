from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.expert_availability import ExpertAvailability
from ...models.expert_availability_decision_request import ExpertAvailabilityDecisionRequest
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: ExpertAvailabilityDecisionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-protected-calls/{uuid}/set-expert-availability/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> ExpertAvailability:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = ExpertAvailability.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[ExpertAvailability]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: ExpertAvailabilityDecisionRequest,
) -> Response[ExpertAvailability]:
    """Decide whether an expert is available for a round

     Confirm or override a panel member's own answer whether they are available to evaluate the round's
    proposals; null leaves it to their answer again. On a call asking for available experts, only an
    available member is offered and given an evaluator role held through the proposal's panel. Refused
    for someone not a panel member of the round, and once the round's results are out.

    Args:
        uuid (UUID):
        body (ExpertAvailabilityDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExpertAvailability]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: ExpertAvailabilityDecisionRequest,
) -> ExpertAvailability:
    """Decide whether an expert is available for a round

     Confirm or override a panel member's own answer whether they are available to evaluate the round's
    proposals; null leaves it to their answer again. On a call asking for available experts, only an
    available member is offered and given an evaluator role held through the proposal's panel. Refused
    for someone not a panel member of the round, and once the round's results are out.

    Args:
        uuid (UUID):
        body (ExpertAvailabilityDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExpertAvailability
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: ExpertAvailabilityDecisionRequest,
) -> Response[ExpertAvailability]:
    """Decide whether an expert is available for a round

     Confirm or override a panel member's own answer whether they are available to evaluate the round's
    proposals; null leaves it to their answer again. On a call asking for available experts, only an
    available member is offered and given an evaluator role held through the proposal's panel. Refused
    for someone not a panel member of the round, and once the round's results are out.

    Args:
        uuid (UUID):
        body (ExpertAvailabilityDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExpertAvailability]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: ExpertAvailabilityDecisionRequest,
) -> ExpertAvailability:
    """Decide whether an expert is available for a round

     Confirm or override a panel member's own answer whether they are available to evaluate the round's
    proposals; null leaves it to their answer again. On a call asking for available experts, only an
    available member is offered and given an evaluator role held through the proposal's panel. Refused
    for someone not a panel member of the round, and once the round's results are out.

    Args:
        uuid (UUID):
        body (ExpertAvailabilityDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExpertAvailability
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
