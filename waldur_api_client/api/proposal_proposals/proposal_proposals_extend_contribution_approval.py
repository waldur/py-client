from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.extend_contribution_approval_request import ExtendContributionApprovalRequest
from ...models.step_contribution import StepContribution
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: ExtendContributionApprovalRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-proposals/{uuid}/extend_contribution_approval/",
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
    body: ExtendContributionApprovalRequest,
) -> Response[StepContribution]:
    """Give one of those asked to approve a contribution another due date. Theirs alone moves, and their
    reminders are sent again for it. For the call's managers and organizers, and staff.

    Args:
        uuid (UUID):
        body (ExtendContributionApprovalRequest):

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
    body: ExtendContributionApprovalRequest,
) -> StepContribution:
    """Give one of those asked to approve a contribution another due date. Theirs alone moves, and their
    reminders are sent again for it. For the call's managers and organizers, and staff.

    Args:
        uuid (UUID):
        body (ExtendContributionApprovalRequest):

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
    body: ExtendContributionApprovalRequest,
) -> Response[StepContribution]:
    """Give one of those asked to approve a contribution another due date. Theirs alone moves, and their
    reminders are sent again for it. For the call's managers and organizers, and staff.

    Args:
        uuid (UUID):
        body (ExtendContributionApprovalRequest):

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
    body: ExtendContributionApprovalRequest,
) -> StepContribution:
    """Give one of those asked to approve a contribution another due date. Theirs alone moves, and their
    reminders are sent again for it. For the call's managers and organizers, and staff.

    Args:
        uuid (UUID):
        body (ExtendContributionApprovalRequest):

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
