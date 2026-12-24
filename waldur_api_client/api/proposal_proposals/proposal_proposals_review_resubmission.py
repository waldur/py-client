from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.proposal import Proposal
from ...models.proposal_review_resubmission_request import ProposalReviewResubmissionRequest
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: ProposalReviewResubmissionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-proposals/{uuid}/review_resubmission/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Proposal:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = Proposal.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Proposal]:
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
    body: ProposalReviewResubmissionRequest,
) -> Response[Proposal]:
    """Confirm that the proposal resubmits the earlier one its applicant names, or clear the link. For
    those who manage the call, until the report that starts from the earlier one is submitted. Logged on
    the proposal's event feed, which the applicant team does not read.

    Args:
        uuid (UUID):
        body (ProposalReviewResubmissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Proposal]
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
    body: ProposalReviewResubmissionRequest,
) -> Proposal:
    """Confirm that the proposal resubmits the earlier one its applicant names, or clear the link. For
    those who manage the call, until the report that starts from the earlier one is submitted. Logged on
    the proposal's event feed, which the applicant team does not read.

    Args:
        uuid (UUID):
        body (ProposalReviewResubmissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Proposal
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
    body: ProposalReviewResubmissionRequest,
) -> Response[Proposal]:
    """Confirm that the proposal resubmits the earlier one its applicant names, or clear the link. For
    those who manage the call, until the report that starts from the earlier one is submitted. Logged on
    the proposal's event feed, which the applicant team does not read.

    Args:
        uuid (UUID):
        body (ProposalReviewResubmissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Proposal]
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
    body: ProposalReviewResubmissionRequest,
) -> Proposal:
    """Confirm that the proposal resubmits the earlier one its applicant names, or clear the link. For
    those who manage the call, until the report that starts from the earlier one is submitted. Logged on
    the proposal's event feed, which the applicant team does not read.

    Args:
        uuid (UUID):
        body (ProposalReviewResubmissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Proposal
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
