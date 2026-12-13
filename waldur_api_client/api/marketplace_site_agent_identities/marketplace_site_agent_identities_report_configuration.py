from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_configuration_report_request_request import AgentConfigurationReportRequestRequest
from ...models.agent_configuration_status import AgentConfigurationStatus
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: AgentConfigurationReportRequestRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/marketplace-site-agent-identities/{uuid}/report_configuration/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> AgentConfigurationStatus:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = AgentConfigurationStatus.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[AgentConfigurationStatus]:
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
    body: AgentConfigurationReportRequestRequest,
) -> Response[AgentConfigurationStatus]:
    """Report the configuration version an agent process loaded

     Called by a site agent that takes its configuration from Waldur (configuration_source: waldur), at
    start and then periodically: records the version of site_agent_config the agent process loaded, and
    answers whether Waldur now serves another one and what changed since, by key only. The agent keeps
    what it loaded until restarted. Site agent offerings only.

    Args:
        uuid (UUID):
        body (AgentConfigurationReportRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentConfigurationStatus]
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
    body: AgentConfigurationReportRequestRequest,
) -> AgentConfigurationStatus:
    """Report the configuration version an agent process loaded

     Called by a site agent that takes its configuration from Waldur (configuration_source: waldur), at
    start and then periodically: records the version of site_agent_config the agent process loaded, and
    answers whether Waldur now serves another one and what changed since, by key only. The agent keeps
    what it loaded until restarted. Site agent offerings only.

    Args:
        uuid (UUID):
        body (AgentConfigurationReportRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentConfigurationStatus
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
    body: AgentConfigurationReportRequestRequest,
) -> Response[AgentConfigurationStatus]:
    """Report the configuration version an agent process loaded

     Called by a site agent that takes its configuration from Waldur (configuration_source: waldur), at
    start and then periodically: records the version of site_agent_config the agent process loaded, and
    answers whether Waldur now serves another one and what changed since, by key only. The agent keeps
    what it loaded until restarted. Site agent offerings only.

    Args:
        uuid (UUID):
        body (AgentConfigurationReportRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentConfigurationStatus]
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
    body: AgentConfigurationReportRequestRequest,
) -> AgentConfigurationStatus:
    """Report the configuration version an agent process loaded

     Called by a site agent that takes its configuration from Waldur (configuration_source: waldur), at
    start and then periodically: records the version of site_agent_config the agent process loaded, and
    answers whether Waldur now serves another one and what changed since, by key only. The agent keeps
    what it loaded until restarted. Site agent offerings only.

    Args:
        uuid (UUID):
        body (AgentConfigurationReportRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentConfigurationStatus
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
