import datetime
from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.facet import Facet
from ...models.feedback_report_staff_o_enum import FeedbackReportStaffOEnum
from ...models.feedback_report_state_enum import FeedbackReportStateEnum
from ...models.sentiment_enum import SentimentEnum
from ...types import UNSET, Response, Unset
from ...utils import parse_link_header


def _get_kwargs(
    *,
    assignee_uuid: Union[Unset, UUID] = UNSET,
    backend_id: Union[Unset, str] = UNSET,
    backend_version: Union[Unset, list[str]] = UNSET,
    collector_uuid: Union[Unset, UUID] = UNSET,
    created_after: Union[Unset, datetime.date] = UNSET,
    created_before: Union[Unset, datetime.date] = UNSET,
    customer_uuid: Union[Unset, UUID] = UNSET,
    duplicate_of_uuid: Union[Unset, list[UUID]] = UNSET,
    facet: Union[Unset, str] = UNSET,
    facet_limit: Union[Unset, int] = UNSET,
    facet_q: Union[Unset, str] = UNSET,
    frontend_version: Union[Unset, list[str]] = UNSET,
    has_backend_id: Union[Unset, bool] = UNSET,
    has_screenshot: Union[Unset, bool] = UNSET,
    micro_app: Union[Unset, str] = UNSET,
    o: Union[Unset, list[FeedbackReportStaffOEnum]] = UNSET,
    query: Union[Unset, str] = UNSET,
    route_name: Union[Unset, list[str]] = UNSET,
    screenshot_shareable: Union[Unset, bool] = UNSET,
    sentiment: Union[Unset, list[SentimentEnum]] = UNSET,
    state: Union[Unset, list[FeedbackReportStateEnum]] = UNSET,
    tag: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_assignee_uuid: Union[Unset, str] = UNSET
    if not isinstance(assignee_uuid, Unset):
        json_assignee_uuid = str(assignee_uuid)
    params["assignee_uuid"] = json_assignee_uuid

    params["backend_id"] = backend_id

    json_backend_version: Union[Unset, list[str]] = UNSET
    if not isinstance(backend_version, Unset):
        json_backend_version = backend_version

    params["backend_version"] = json_backend_version

    json_collector_uuid: Union[Unset, str] = UNSET
    if not isinstance(collector_uuid, Unset):
        json_collector_uuid = str(collector_uuid)
    params["collector_uuid"] = json_collector_uuid

    json_created_after: Union[Unset, str] = UNSET
    if not isinstance(created_after, Unset):
        json_created_after = created_after.isoformat()
    params["created_after"] = json_created_after

    json_created_before: Union[Unset, str] = UNSET
    if not isinstance(created_before, Unset):
        json_created_before = created_before.isoformat()
    params["created_before"] = json_created_before

    json_customer_uuid: Union[Unset, str] = UNSET
    if not isinstance(customer_uuid, Unset):
        json_customer_uuid = str(customer_uuid)
    params["customer_uuid"] = json_customer_uuid

    json_duplicate_of_uuid: Union[Unset, list[str]] = UNSET
    if not isinstance(duplicate_of_uuid, Unset):
        json_duplicate_of_uuid = []
        for duplicate_of_uuid_item_data in duplicate_of_uuid:
            duplicate_of_uuid_item = str(duplicate_of_uuid_item_data)
            json_duplicate_of_uuid.append(duplicate_of_uuid_item)

    params["duplicate_of_uuid"] = json_duplicate_of_uuid

    params["facet"] = facet

    params["facet_limit"] = facet_limit

    params["facet_q"] = facet_q

    json_frontend_version: Union[Unset, list[str]] = UNSET
    if not isinstance(frontend_version, Unset):
        json_frontend_version = frontend_version

    params["frontend_version"] = json_frontend_version

    params["has_backend_id"] = has_backend_id

    params["has_screenshot"] = has_screenshot

    params["micro_app"] = micro_app

    json_o: Union[Unset, list[str]] = UNSET
    if not isinstance(o, Unset):
        json_o = []
        for o_item_data in o:
            o_item = o_item_data.value
            json_o.append(o_item)

    params["o"] = json_o

    params["query"] = query

    json_route_name: Union[Unset, list[str]] = UNSET
    if not isinstance(route_name, Unset):
        json_route_name = route_name

    params["route_name"] = json_route_name

    params["screenshot_shareable"] = screenshot_shareable

    json_sentiment: Union[Unset, list[str]] = UNSET
    if not isinstance(sentiment, Unset):
        json_sentiment = []
        for sentiment_item_data in sentiment:
            sentiment_item = sentiment_item_data.value
            json_sentiment.append(sentiment_item)

    params["sentiment"] = json_sentiment

    json_state: Union[Unset, list[str]] = UNSET
    if not isinstance(state, Unset):
        json_state = []
        for state_item_data in state:
            state_item = state_item_data.value
            json_state.append(state_item)

    params["state"] = json_state

    params["tag"] = tag

    json_user_uuid: Union[Unset, str] = UNSET
    if not isinstance(user_uuid, Unset):
        json_user_uuid = str(user_uuid)
    params["user_uuid"] = json_user_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/feedback-reports/facets/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> list["Facet"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Facet.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[list["Facet"]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    assignee_uuid: Union[Unset, UUID] = UNSET,
    backend_id: Union[Unset, str] = UNSET,
    backend_version: Union[Unset, list[str]] = UNSET,
    collector_uuid: Union[Unset, UUID] = UNSET,
    created_after: Union[Unset, datetime.date] = UNSET,
    created_before: Union[Unset, datetime.date] = UNSET,
    customer_uuid: Union[Unset, UUID] = UNSET,
    duplicate_of_uuid: Union[Unset, list[UUID]] = UNSET,
    facet: Union[Unset, str] = UNSET,
    facet_limit: Union[Unset, int] = UNSET,
    facet_q: Union[Unset, str] = UNSET,
    frontend_version: Union[Unset, list[str]] = UNSET,
    has_backend_id: Union[Unset, bool] = UNSET,
    has_screenshot: Union[Unset, bool] = UNSET,
    micro_app: Union[Unset, str] = UNSET,
    o: Union[Unset, list[FeedbackReportStaffOEnum]] = UNSET,
    query: Union[Unset, str] = UNSET,
    route_name: Union[Unset, list[str]] = UNSET,
    screenshot_shareable: Union[Unset, bool] = UNSET,
    sentiment: Union[Unset, list[SentimentEnum]] = UNSET,
    state: Union[Unset, list[FeedbackReportStateEnum]] = UNSET,
    tag: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> Response[list["Facet"]]:
    """Count the values each filter can still take

     Accepts the same filters as the list. Each facet is counted under every filter except its own, so
    its values are those that still have rows given the other selections and search.

    Args:
        assignee_uuid (Union[Unset, UUID]):
        backend_id (Union[Unset, str]):
        backend_version (Union[Unset, list[str]]):
        collector_uuid (Union[Unset, UUID]):
        created_after (Union[Unset, datetime.date]):
        created_before (Union[Unset, datetime.date]):
        customer_uuid (Union[Unset, UUID]):
        duplicate_of_uuid (Union[Unset, list[UUID]]):
        facet (Union[Unset, str]):
        facet_limit (Union[Unset, int]):
        facet_q (Union[Unset, str]):
        frontend_version (Union[Unset, list[str]]):
        has_backend_id (Union[Unset, bool]):
        has_screenshot (Union[Unset, bool]):
        micro_app (Union[Unset, str]):
        o (Union[Unset, list[FeedbackReportStaffOEnum]]):
        query (Union[Unset, str]):
        route_name (Union[Unset, list[str]]):
        screenshot_shareable (Union[Unset, bool]):
        sentiment (Union[Unset, list[SentimentEnum]]):
        state (Union[Unset, list[FeedbackReportStateEnum]]):
        tag (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['Facet']]
    """

    kwargs = _get_kwargs(
        assignee_uuid=assignee_uuid,
        backend_id=backend_id,
        backend_version=backend_version,
        collector_uuid=collector_uuid,
        created_after=created_after,
        created_before=created_before,
        customer_uuid=customer_uuid,
        duplicate_of_uuid=duplicate_of_uuid,
        facet=facet,
        facet_limit=facet_limit,
        facet_q=facet_q,
        frontend_version=frontend_version,
        has_backend_id=has_backend_id,
        has_screenshot=has_screenshot,
        micro_app=micro_app,
        o=o,
        query=query,
        route_name=route_name,
        screenshot_shareable=screenshot_shareable,
        sentiment=sentiment,
        state=state,
        tag=tag,
        user_uuid=user_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    assignee_uuid: Union[Unset, UUID] = UNSET,
    backend_id: Union[Unset, str] = UNSET,
    backend_version: Union[Unset, list[str]] = UNSET,
    collector_uuid: Union[Unset, UUID] = UNSET,
    created_after: Union[Unset, datetime.date] = UNSET,
    created_before: Union[Unset, datetime.date] = UNSET,
    customer_uuid: Union[Unset, UUID] = UNSET,
    duplicate_of_uuid: Union[Unset, list[UUID]] = UNSET,
    facet: Union[Unset, str] = UNSET,
    facet_limit: Union[Unset, int] = UNSET,
    facet_q: Union[Unset, str] = UNSET,
    frontend_version: Union[Unset, list[str]] = UNSET,
    has_backend_id: Union[Unset, bool] = UNSET,
    has_screenshot: Union[Unset, bool] = UNSET,
    micro_app: Union[Unset, str] = UNSET,
    o: Union[Unset, list[FeedbackReportStaffOEnum]] = UNSET,
    query: Union[Unset, str] = UNSET,
    route_name: Union[Unset, list[str]] = UNSET,
    screenshot_shareable: Union[Unset, bool] = UNSET,
    sentiment: Union[Unset, list[SentimentEnum]] = UNSET,
    state: Union[Unset, list[FeedbackReportStateEnum]] = UNSET,
    tag: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["Facet"]:
    """Count the values each filter can still take

     Accepts the same filters as the list. Each facet is counted under every filter except its own, so
    its values are those that still have rows given the other selections and search.

    Args:
        assignee_uuid (Union[Unset, UUID]):
        backend_id (Union[Unset, str]):
        backend_version (Union[Unset, list[str]]):
        collector_uuid (Union[Unset, UUID]):
        created_after (Union[Unset, datetime.date]):
        created_before (Union[Unset, datetime.date]):
        customer_uuid (Union[Unset, UUID]):
        duplicate_of_uuid (Union[Unset, list[UUID]]):
        facet (Union[Unset, str]):
        facet_limit (Union[Unset, int]):
        facet_q (Union[Unset, str]):
        frontend_version (Union[Unset, list[str]]):
        has_backend_id (Union[Unset, bool]):
        has_screenshot (Union[Unset, bool]):
        micro_app (Union[Unset, str]):
        o (Union[Unset, list[FeedbackReportStaffOEnum]]):
        query (Union[Unset, str]):
        route_name (Union[Unset, list[str]]):
        screenshot_shareable (Union[Unset, bool]):
        sentiment (Union[Unset, list[SentimentEnum]]):
        state (Union[Unset, list[FeedbackReportStateEnum]]):
        tag (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['Facet']
    """

    return sync_detailed(
        client=client,
        assignee_uuid=assignee_uuid,
        backend_id=backend_id,
        backend_version=backend_version,
        collector_uuid=collector_uuid,
        created_after=created_after,
        created_before=created_before,
        customer_uuid=customer_uuid,
        duplicate_of_uuid=duplicate_of_uuid,
        facet=facet,
        facet_limit=facet_limit,
        facet_q=facet_q,
        frontend_version=frontend_version,
        has_backend_id=has_backend_id,
        has_screenshot=has_screenshot,
        micro_app=micro_app,
        o=o,
        query=query,
        route_name=route_name,
        screenshot_shareable=screenshot_shareable,
        sentiment=sentiment,
        state=state,
        tag=tag,
        user_uuid=user_uuid,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    assignee_uuid: Union[Unset, UUID] = UNSET,
    backend_id: Union[Unset, str] = UNSET,
    backend_version: Union[Unset, list[str]] = UNSET,
    collector_uuid: Union[Unset, UUID] = UNSET,
    created_after: Union[Unset, datetime.date] = UNSET,
    created_before: Union[Unset, datetime.date] = UNSET,
    customer_uuid: Union[Unset, UUID] = UNSET,
    duplicate_of_uuid: Union[Unset, list[UUID]] = UNSET,
    facet: Union[Unset, str] = UNSET,
    facet_limit: Union[Unset, int] = UNSET,
    facet_q: Union[Unset, str] = UNSET,
    frontend_version: Union[Unset, list[str]] = UNSET,
    has_backend_id: Union[Unset, bool] = UNSET,
    has_screenshot: Union[Unset, bool] = UNSET,
    micro_app: Union[Unset, str] = UNSET,
    o: Union[Unset, list[FeedbackReportStaffOEnum]] = UNSET,
    query: Union[Unset, str] = UNSET,
    route_name: Union[Unset, list[str]] = UNSET,
    screenshot_shareable: Union[Unset, bool] = UNSET,
    sentiment: Union[Unset, list[SentimentEnum]] = UNSET,
    state: Union[Unset, list[FeedbackReportStateEnum]] = UNSET,
    tag: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> Response[list["Facet"]]:
    """Count the values each filter can still take

     Accepts the same filters as the list. Each facet is counted under every filter except its own, so
    its values are those that still have rows given the other selections and search.

    Args:
        assignee_uuid (Union[Unset, UUID]):
        backend_id (Union[Unset, str]):
        backend_version (Union[Unset, list[str]]):
        collector_uuid (Union[Unset, UUID]):
        created_after (Union[Unset, datetime.date]):
        created_before (Union[Unset, datetime.date]):
        customer_uuid (Union[Unset, UUID]):
        duplicate_of_uuid (Union[Unset, list[UUID]]):
        facet (Union[Unset, str]):
        facet_limit (Union[Unset, int]):
        facet_q (Union[Unset, str]):
        frontend_version (Union[Unset, list[str]]):
        has_backend_id (Union[Unset, bool]):
        has_screenshot (Union[Unset, bool]):
        micro_app (Union[Unset, str]):
        o (Union[Unset, list[FeedbackReportStaffOEnum]]):
        query (Union[Unset, str]):
        route_name (Union[Unset, list[str]]):
        screenshot_shareable (Union[Unset, bool]):
        sentiment (Union[Unset, list[SentimentEnum]]):
        state (Union[Unset, list[FeedbackReportStateEnum]]):
        tag (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['Facet']]
    """

    kwargs = _get_kwargs(
        assignee_uuid=assignee_uuid,
        backend_id=backend_id,
        backend_version=backend_version,
        collector_uuid=collector_uuid,
        created_after=created_after,
        created_before=created_before,
        customer_uuid=customer_uuid,
        duplicate_of_uuid=duplicate_of_uuid,
        facet=facet,
        facet_limit=facet_limit,
        facet_q=facet_q,
        frontend_version=frontend_version,
        has_backend_id=has_backend_id,
        has_screenshot=has_screenshot,
        micro_app=micro_app,
        o=o,
        query=query,
        route_name=route_name,
        screenshot_shareable=screenshot_shareable,
        sentiment=sentiment,
        state=state,
        tag=tag,
        user_uuid=user_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    assignee_uuid: Union[Unset, UUID] = UNSET,
    backend_id: Union[Unset, str] = UNSET,
    backend_version: Union[Unset, list[str]] = UNSET,
    collector_uuid: Union[Unset, UUID] = UNSET,
    created_after: Union[Unset, datetime.date] = UNSET,
    created_before: Union[Unset, datetime.date] = UNSET,
    customer_uuid: Union[Unset, UUID] = UNSET,
    duplicate_of_uuid: Union[Unset, list[UUID]] = UNSET,
    facet: Union[Unset, str] = UNSET,
    facet_limit: Union[Unset, int] = UNSET,
    facet_q: Union[Unset, str] = UNSET,
    frontend_version: Union[Unset, list[str]] = UNSET,
    has_backend_id: Union[Unset, bool] = UNSET,
    has_screenshot: Union[Unset, bool] = UNSET,
    micro_app: Union[Unset, str] = UNSET,
    o: Union[Unset, list[FeedbackReportStaffOEnum]] = UNSET,
    query: Union[Unset, str] = UNSET,
    route_name: Union[Unset, list[str]] = UNSET,
    screenshot_shareable: Union[Unset, bool] = UNSET,
    sentiment: Union[Unset, list[SentimentEnum]] = UNSET,
    state: Union[Unset, list[FeedbackReportStateEnum]] = UNSET,
    tag: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["Facet"]:
    """Count the values each filter can still take

     Accepts the same filters as the list. Each facet is counted under every filter except its own, so
    its values are those that still have rows given the other selections and search.

    Args:
        assignee_uuid (Union[Unset, UUID]):
        backend_id (Union[Unset, str]):
        backend_version (Union[Unset, list[str]]):
        collector_uuid (Union[Unset, UUID]):
        created_after (Union[Unset, datetime.date]):
        created_before (Union[Unset, datetime.date]):
        customer_uuid (Union[Unset, UUID]):
        duplicate_of_uuid (Union[Unset, list[UUID]]):
        facet (Union[Unset, str]):
        facet_limit (Union[Unset, int]):
        facet_q (Union[Unset, str]):
        frontend_version (Union[Unset, list[str]]):
        has_backend_id (Union[Unset, bool]):
        has_screenshot (Union[Unset, bool]):
        micro_app (Union[Unset, str]):
        o (Union[Unset, list[FeedbackReportStaffOEnum]]):
        query (Union[Unset, str]):
        route_name (Union[Unset, list[str]]):
        screenshot_shareable (Union[Unset, bool]):
        sentiment (Union[Unset, list[SentimentEnum]]):
        state (Union[Unset, list[FeedbackReportStateEnum]]):
        tag (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['Facet']
    """

    return (
        await asyncio_detailed(
            client=client,
            assignee_uuid=assignee_uuid,
            backend_id=backend_id,
            backend_version=backend_version,
            collector_uuid=collector_uuid,
            created_after=created_after,
            created_before=created_before,
            customer_uuid=customer_uuid,
            duplicate_of_uuid=duplicate_of_uuid,
            facet=facet,
            facet_limit=facet_limit,
            facet_q=facet_q,
            frontend_version=frontend_version,
            has_backend_id=has_backend_id,
            has_screenshot=has_screenshot,
            micro_app=micro_app,
            o=o,
            query=query,
            route_name=route_name,
            screenshot_shareable=screenshot_shareable,
            sentiment=sentiment,
            state=state,
            tag=tag,
            user_uuid=user_uuid,
        )
    ).parsed


def sync_all(
    *,
    client: AuthenticatedClient,
    assignee_uuid: Union[Unset, UUID] = UNSET,
    backend_id: Union[Unset, str] = UNSET,
    backend_version: Union[Unset, list[str]] = UNSET,
    collector_uuid: Union[Unset, UUID] = UNSET,
    created_after: Union[Unset, datetime.date] = UNSET,
    created_before: Union[Unset, datetime.date] = UNSET,
    customer_uuid: Union[Unset, UUID] = UNSET,
    duplicate_of_uuid: Union[Unset, list[UUID]] = UNSET,
    facet: Union[Unset, str] = UNSET,
    facet_limit: Union[Unset, int] = UNSET,
    facet_q: Union[Unset, str] = UNSET,
    frontend_version: Union[Unset, list[str]] = UNSET,
    has_backend_id: Union[Unset, bool] = UNSET,
    has_screenshot: Union[Unset, bool] = UNSET,
    micro_app: Union[Unset, str] = UNSET,
    o: Union[Unset, list[FeedbackReportStaffOEnum]] = UNSET,
    query: Union[Unset, str] = UNSET,
    route_name: Union[Unset, list[str]] = UNSET,
    screenshot_shareable: Union[Unset, bool] = UNSET,
    sentiment: Union[Unset, list[SentimentEnum]] = UNSET,
    state: Union[Unset, list[FeedbackReportStateEnum]] = UNSET,
    tag: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["Facet"]:
    """Get All Pages

     Fetch all pages of paginated results. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        assignee_uuid (Union[Unset, UUID]):
        backend_id (Union[Unset, str]):
        backend_version (Union[Unset, list[str]]):
        collector_uuid (Union[Unset, UUID]):
        created_after (Union[Unset, datetime.date]):
        created_before (Union[Unset, datetime.date]):
        customer_uuid (Union[Unset, UUID]):
        duplicate_of_uuid (Union[Unset, list[UUID]]):
        facet (Union[Unset, str]):
        facet_limit (Union[Unset, int]):
        facet_q (Union[Unset, str]):
        frontend_version (Union[Unset, list[str]]):
        has_backend_id (Union[Unset, bool]):
        has_screenshot (Union[Unset, bool]):
        micro_app (Union[Unset, str]):
        o (Union[Unset, list[FeedbackReportStaffOEnum]]):
        query (Union[Unset, str]):
        route_name (Union[Unset, list[str]]):
        screenshot_shareable (Union[Unset, bool]):
        sentiment (Union[Unset, list[SentimentEnum]]):
        state (Union[Unset, list[FeedbackReportStateEnum]]):
        tag (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['Facet']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[Facet] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        assignee_uuid=assignee_uuid,
        backend_id=backend_id,
        backend_version=backend_version,
        collector_uuid=collector_uuid,
        created_after=created_after,
        created_before=created_before,
        customer_uuid=customer_uuid,
        duplicate_of_uuid=duplicate_of_uuid,
        facet=facet,
        facet_limit=facet_limit,
        facet_q=facet_q,
        frontend_version=frontend_version,
        has_backend_id=has_backend_id,
        has_screenshot=has_screenshot,
        micro_app=micro_app,
        o=o,
        query=query,
        route_name=route_name,
        screenshot_shareable=screenshot_shareable,
        sentiment=sentiment,
        state=state,
        tag=tag,
        user_uuid=user_uuid,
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
    *,
    client: AuthenticatedClient,
    assignee_uuid: Union[Unset, UUID] = UNSET,
    backend_id: Union[Unset, str] = UNSET,
    backend_version: Union[Unset, list[str]] = UNSET,
    collector_uuid: Union[Unset, UUID] = UNSET,
    created_after: Union[Unset, datetime.date] = UNSET,
    created_before: Union[Unset, datetime.date] = UNSET,
    customer_uuid: Union[Unset, UUID] = UNSET,
    duplicate_of_uuid: Union[Unset, list[UUID]] = UNSET,
    facet: Union[Unset, str] = UNSET,
    facet_limit: Union[Unset, int] = UNSET,
    facet_q: Union[Unset, str] = UNSET,
    frontend_version: Union[Unset, list[str]] = UNSET,
    has_backend_id: Union[Unset, bool] = UNSET,
    has_screenshot: Union[Unset, bool] = UNSET,
    micro_app: Union[Unset, str] = UNSET,
    o: Union[Unset, list[FeedbackReportStaffOEnum]] = UNSET,
    query: Union[Unset, str] = UNSET,
    route_name: Union[Unset, list[str]] = UNSET,
    screenshot_shareable: Union[Unset, bool] = UNSET,
    sentiment: Union[Unset, list[SentimentEnum]] = UNSET,
    state: Union[Unset, list[FeedbackReportStateEnum]] = UNSET,
    tag: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["Facet"]:
    """Get All Pages (Async)

     Fetch all pages of paginated results asynchronously. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        assignee_uuid (Union[Unset, UUID]):
        backend_id (Union[Unset, str]):
        backend_version (Union[Unset, list[str]]):
        collector_uuid (Union[Unset, UUID]):
        created_after (Union[Unset, datetime.date]):
        created_before (Union[Unset, datetime.date]):
        customer_uuid (Union[Unset, UUID]):
        duplicate_of_uuid (Union[Unset, list[UUID]]):
        facet (Union[Unset, str]):
        facet_limit (Union[Unset, int]):
        facet_q (Union[Unset, str]):
        frontend_version (Union[Unset, list[str]]):
        has_backend_id (Union[Unset, bool]):
        has_screenshot (Union[Unset, bool]):
        micro_app (Union[Unset, str]):
        o (Union[Unset, list[FeedbackReportStaffOEnum]]):
        query (Union[Unset, str]):
        route_name (Union[Unset, list[str]]):
        screenshot_shareable (Union[Unset, bool]):
        sentiment (Union[Unset, list[SentimentEnum]]):
        state (Union[Unset, list[FeedbackReportStateEnum]]):
        tag (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['Facet']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[Facet] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        assignee_uuid=assignee_uuid,
        backend_id=backend_id,
        backend_version=backend_version,
        collector_uuid=collector_uuid,
        created_after=created_after,
        created_before=created_before,
        customer_uuid=customer_uuid,
        duplicate_of_uuid=duplicate_of_uuid,
        facet=facet,
        facet_limit=facet_limit,
        facet_q=facet_q,
        frontend_version=frontend_version,
        has_backend_id=has_backend_id,
        has_screenshot=has_screenshot,
        micro_app=micro_app,
        o=o,
        query=query,
        route_name=route_name,
        screenshot_shareable=screenshot_shareable,
        sentiment=sentiment,
        state=state,
        tag=tag,
        user_uuid=user_uuid,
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
