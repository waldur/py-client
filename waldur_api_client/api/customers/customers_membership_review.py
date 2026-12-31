from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.customer_membership_review import CustomerMembershipReview
from ...models.customer_membership_review_request import CustomerMembershipReviewRequest
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: CustomerMembershipReviewRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/customers/{uuid}/membership-review/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> CustomerMembershipReview:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = CustomerMembershipReview.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[CustomerMembershipReview]:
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
    body: CustomerMembershipReviewRequest,
) -> Response[CustomerMembershipReview]:
    """Update membership review settings

     Switch quarterly project membership reviews, their pop-up and their emails on or off. Owners and
    staff may.

    Args:
        uuid (UUID):
        body (CustomerMembershipReviewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomerMembershipReview]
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
    body: CustomerMembershipReviewRequest,
) -> CustomerMembershipReview:
    """Update membership review settings

     Switch quarterly project membership reviews, their pop-up and their emails on or off. Owners and
    staff may.

    Args:
        uuid (UUID):
        body (CustomerMembershipReviewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomerMembershipReview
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
    body: CustomerMembershipReviewRequest,
) -> Response[CustomerMembershipReview]:
    """Update membership review settings

     Switch quarterly project membership reviews, their pop-up and their emails on or off. Owners and
    staff may.

    Args:
        uuid (UUID):
        body (CustomerMembershipReviewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomerMembershipReview]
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
    body: CustomerMembershipReviewRequest,
) -> CustomerMembershipReview:
    """Update membership review settings

     Switch quarterly project membership reviews, their pop-up and their emails on or off. Owners and
    staff may.

    Args:
        uuid (UUID):
        body (CustomerMembershipReviewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomerMembershipReview
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
