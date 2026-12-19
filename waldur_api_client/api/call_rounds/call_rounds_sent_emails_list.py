from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.notification_delivery_status_enum import NotificationDeliveryStatusEnum
from ...models.round_sent_mail import RoundSentMail
from ...types import UNSET, Response, Unset
from ...utils import parse_link_header


def _get_kwargs(
    uuid: UUID,
    *,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["page"] = page

    params["page_size"] = page_size

    json_proposal_uuid: Union[Unset, str] = UNSET
    if not isinstance(proposal_uuid, Unset):
        json_proposal_uuid = str(proposal_uuid)
    params["proposal_uuid"] = json_proposal_uuid

    params["seen"] = seen

    json_status: Union[Unset, list[str]] = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item = status_item_data.value
            json_status.append(status_item)

    params["status"] = json_status

    json_template: Union[Unset, list[str]] = UNSET
    if not isinstance(template, Unset):
        json_template = template

    params["template"] = json_template

    json_trigger: Union[Unset, list[str]] = UNSET
    if not isinstance(trigger, Unset):
        json_trigger = trigger

    params["trigger"] = json_trigger

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/call-rounds/{uuid}/sent-emails/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> list["RoundSentMail"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RoundSentMail.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["RoundSentMail"]]:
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
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> Response[list["RoundSentMail"]]:
    """Workflow mail sent for the round's proposals

     One row per recipient of every workflow mail sent for the round's proposals, newest first: the
    proposal, the template and what it was sent on, the recipient, when, and whether it was handed to
    the mail server, failed or not sent because the notification is switched off. Bounces after the
    handover are not seen. Mail sent before these were kept is not listed; a proposal's workflow-
    timeline still shows it. For the call's managers and those who configure it, staff and support;
    never the mail of a proposal whose applicant team the caller is on.

    Args:
        uuid (UUID):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        proposal_uuid (Union[Unset, UUID]):
        seen (Union[Unset, bool]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        template (Union[Unset, list[str]]):
        trigger (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['RoundSentMail']]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        page=page,
        page_size=page_size,
        proposal_uuid=proposal_uuid,
        seen=seen,
        status=status,
        template=template,
        trigger=trigger,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> list["RoundSentMail"]:
    """Workflow mail sent for the round's proposals

     One row per recipient of every workflow mail sent for the round's proposals, newest first: the
    proposal, the template and what it was sent on, the recipient, when, and whether it was handed to
    the mail server, failed or not sent because the notification is switched off. Bounces after the
    handover are not seen. Mail sent before these were kept is not listed; a proposal's workflow-
    timeline still shows it. For the call's managers and those who configure it, staff and support;
    never the mail of a proposal whose applicant team the caller is on.

    Args:
        uuid (UUID):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        proposal_uuid (Union[Unset, UUID]):
        seen (Union[Unset, bool]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        template (Union[Unset, list[str]]):
        trigger (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['RoundSentMail']
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        page=page,
        page_size=page_size,
        proposal_uuid=proposal_uuid,
        seen=seen,
        status=status,
        template=template,
        trigger=trigger,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> Response[list["RoundSentMail"]]:
    """Workflow mail sent for the round's proposals

     One row per recipient of every workflow mail sent for the round's proposals, newest first: the
    proposal, the template and what it was sent on, the recipient, when, and whether it was handed to
    the mail server, failed or not sent because the notification is switched off. Bounces after the
    handover are not seen. Mail sent before these were kept is not listed; a proposal's workflow-
    timeline still shows it. For the call's managers and those who configure it, staff and support;
    never the mail of a proposal whose applicant team the caller is on.

    Args:
        uuid (UUID):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        proposal_uuid (Union[Unset, UUID]):
        seen (Union[Unset, bool]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        template (Union[Unset, list[str]]):
        trigger (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['RoundSentMail']]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        page=page,
        page_size=page_size,
        proposal_uuid=proposal_uuid,
        seen=seen,
        status=status,
        template=template,
        trigger=trigger,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> list["RoundSentMail"]:
    """Workflow mail sent for the round's proposals

     One row per recipient of every workflow mail sent for the round's proposals, newest first: the
    proposal, the template and what it was sent on, the recipient, when, and whether it was handed to
    the mail server, failed or not sent because the notification is switched off. Bounces after the
    handover are not seen. Mail sent before these were kept is not listed; a proposal's workflow-
    timeline still shows it. For the call's managers and those who configure it, staff and support;
    never the mail of a proposal whose applicant team the caller is on.

    Args:
        uuid (UUID):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        proposal_uuid (Union[Unset, UUID]):
        seen (Union[Unset, bool]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        template (Union[Unset, list[str]]):
        trigger (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['RoundSentMail']
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            page=page,
            page_size=page_size,
            proposal_uuid=proposal_uuid,
            seen=seen,
            status=status,
            template=template,
            trigger=trigger,
        )
    ).parsed


def sync_all(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> list["RoundSentMail"]:
    """Get All Pages

     Fetch all pages of paginated results. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        uuid (UUID):
        proposal_uuid (Union[Unset, UUID]):
        seen (Union[Unset, bool]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        template (Union[Unset, list[str]]):
        trigger (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['RoundSentMail']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[RoundSentMail] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        uuid=uuid,
        proposal_uuid=proposal_uuid,
        seen=seen,
        status=status,
        template=template,
        trigger=trigger,
    )

    # Set page_size to maximum
    if "params" not in kwargs:
        kwargs["params"] = {}
    kwargs["params"]["page_size"] = 100

    # Make initial request
    response = client.get_httpx_client().request(**kwargs)
    parsed_response = _parse_response(client=client, response=response)

    if parsed_response:
        all_results.extend(parsed_response)

    # Follow pagination links
    while True:
        link_header = response.headers.get("Link", "")
        links = parse_link_header(link_header)

        if "next" not in links:
            break

        # Extract page number from next URL
        next_url = links["next"]
        parsed_url = urlparse(next_url)
        next_params = parse_qs(parsed_url.query)

        if "page" not in next_params:
            break

        # Update only the page parameter, keep all other params
        page_number = next_params["page"][0]
        kwargs["params"]["page"] = page_number

        # Fetch next page
        response = client.get_httpx_client().request(**kwargs)
        parsed_response = _parse_response(client=client, response=response)

        if parsed_response:
            all_results.extend(parsed_response)

    return all_results


async def asyncio_all(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    proposal_uuid: Union[Unset, UUID] = UNSET,
    seen: Union[Unset, bool] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    template: Union[Unset, list[str]] = UNSET,
    trigger: Union[Unset, list[str]] = UNSET,
) -> list["RoundSentMail"]:
    """Get All Pages (Async)

     Fetch all pages of paginated results asynchronously. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        uuid (UUID):
        proposal_uuid (Union[Unset, UUID]):
        seen (Union[Unset, bool]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        template (Union[Unset, list[str]]):
        trigger (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['RoundSentMail']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[RoundSentMail] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        uuid=uuid,
        proposal_uuid=proposal_uuid,
        seen=seen,
        status=status,
        template=template,
        trigger=trigger,
    )

    # Set page_size to maximum
    if "params" not in kwargs:
        kwargs["params"] = {}
    kwargs["params"]["page_size"] = 100

    # Make initial request
    response = await client.get_async_httpx_client().request(**kwargs)
    parsed_response = _parse_response(client=client, response=response)

    if parsed_response:
        all_results.extend(parsed_response)

    # Follow pagination links
    while True:
        link_header = response.headers.get("Link", "")
        links = parse_link_header(link_header)

        if "next" not in links:
            break

        # Extract page number from next URL
        next_url = links["next"]
        parsed_url = urlparse(next_url)
        next_params = parse_qs(parsed_url.query)

        if "page" not in next_params:
            break

        # Update only the page parameter, keep all other params
        page_number = next_params["page"][0]
        kwargs["params"]["page"] = page_number

        # Fetch next page
        response = await client.get_async_httpx_client().request(**kwargs)
        parsed_response = _parse_response(client=client, response=response)

        if parsed_response:
            all_results.extend(parsed_response)

    return all_results
