from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.extend_contribution_request import ExtendContributionRequest
from ...models.step_contribution import StepContribution
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: ExtendContributionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-proposals/{uuid}/extend_contribution/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> StepContribution:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = StepContribution.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[StepContribution]:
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
    body: ExtendContributionRequest,
) -> Response[StepContribution]:
    """Give one open contribution to the proposal a due date later than its step's deadline. Only that
    contribution's date moves: the contributor's other contributions and the other contributions to the
    step keep theirs. The contribution stays open past the step's deadline and the step waits for it; it
    lapses at its own date if still open then. Refused for a contribution submitted, declined, withdrawn
    or expired, on a step that is not active or has no deadline, and on an applicant's step. Logged on
    the proposal's feed for the call team.

    Args:
        uuid (UUID):
        body (ExtendContributionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StepContribution]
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
    body: ExtendContributionRequest,
) -> StepContribution:
    """Give one open contribution to the proposal a due date later than its step's deadline. Only that
    contribution's date moves: the contributor's other contributions and the other contributions to the
    step keep theirs. The contribution stays open past the step's deadline and the step waits for it; it
    lapses at its own date if still open then. Refused for a contribution submitted, declined, withdrawn
    or expired, on a step that is not active or has no deadline, and on an applicant's step. Logged on
    the proposal's feed for the call team.

    Args:
        uuid (UUID):
        body (ExtendContributionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StepContribution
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
    body: ExtendContributionRequest,
) -> Response[StepContribution]:
    """Give one open contribution to the proposal a due date later than its step's deadline. Only that
    contribution's date moves: the contributor's other contributions and the other contributions to the
    step keep theirs. The contribution stays open past the step's deadline and the step waits for it; it
    lapses at its own date if still open then. Refused for a contribution submitted, declined, withdrawn
    or expired, on a step that is not active or has no deadline, and on an applicant's step. Logged on
    the proposal's feed for the call team.

    Args:
        uuid (UUID):
        body (ExtendContributionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StepContribution]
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
    body: ExtendContributionRequest,
) -> StepContribution:
    """Give one open contribution to the proposal a due date later than its step's deadline. Only that
    contribution's date moves: the contributor's other contributions and the other contributions to the
    step keep theirs. The contribution stays open past the step's deadline and the step waits for it; it
    lapses at its own date if still open then. Refused for a contribution submitted, declined, withdrawn
    or expired, on a step that is not active or has no deadline, and on an applicant's step. Logged on
    the proposal's feed for the call team.

    Args:
        uuid (UUID):
        body (ExtendContributionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StepContribution
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
