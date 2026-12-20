from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.expert_availability import ExpertAvailability
from ...models.expert_availability_answer_request import ExpertAvailabilityAnswerRequest
from ...types import Response


def _get_kwargs(
    *,
    body: ExpertAvailabilityAnswerRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/proposal-expert-availability/answer/",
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
    *,
    client: AuthenticatedClient,
    body: ExpertAvailabilityAnswerRequest,
) -> Response[ExpertAvailability]:
    """Answer whether one is available to evaluate a round's proposals. Refused for a round the caller
    holds no panel member role for, and once its results are out. The call managers' decision, when
    made, still counts over the answer.

    Args:
        body (ExpertAvailabilityAnswerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExpertAvailability]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: ExpertAvailabilityAnswerRequest,
) -> ExpertAvailability:
    """Answer whether one is available to evaluate a round's proposals. Refused for a round the caller
    holds no panel member role for, and once its results are out. The call managers' decision, when
    made, still counts over the answer.

    Args:
        body (ExpertAvailabilityAnswerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExpertAvailability
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ExpertAvailabilityAnswerRequest,
) -> Response[ExpertAvailability]:
    """Answer whether one is available to evaluate a round's proposals. Refused for a round the caller
    holds no panel member role for, and once its results are out. The call managers' decision, when
    made, still counts over the answer.

    Args:
        body (ExpertAvailabilityAnswerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExpertAvailability]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ExpertAvailabilityAnswerRequest,
) -> ExpertAvailability:
    """Answer whether one is available to evaluate a round's proposals. Refused for a round the caller
    holds no panel member role for, and once its results are out. The call managers' decision, when
    made, still counts over the answer.

    Args:
        body (ExpertAvailabilityAnswerRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExpertAvailability
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
