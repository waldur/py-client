from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.answer_file_upload_request import AnswerFileUploadRequest
from ...models.answer_file_upload_response import AnswerFileUploadResponse
from ...types import Response


def _get_kwargs(
    uuid: str,
    obj_uuid: str,
    *,
    body: AnswerFileUploadRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-proposals/{uuid}/resources/{obj_uuid}/upload_answer_file/",
    }

    _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[AnswerFileUploadResponse, Any]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 201:
        response_201 = AnswerFileUploadResponse.from_dict(response.json())

        return response_201
    if response.status_code == 400:
        response_400 = response.json()
        return response_400
    if response.status_code == 404:
        response_404 = response.json()
        return response_404
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[AnswerFileUploadResponse, Any]]:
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
    body: AnswerFileUploadRequest,
) -> Response[Union[AnswerFileUploadResponse, Any]]:
    """Upload one file for a file question the call offering asks of this resource request, apart from the
    answers, for resource_submit_answers to name by the stored_file_id returned. Open to whoever may
    answer the questions.

    Args:
        uuid (str):
        obj_uuid (str):
        body (AnswerFileUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AnswerFileUploadResponse, Any]]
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
    body: AnswerFileUploadRequest,
) -> Union[AnswerFileUploadResponse, Any]:
    """Upload one file for a file question the call offering asks of this resource request, apart from the
    answers, for resource_submit_answers to name by the stored_file_id returned. Open to whoever may
    answer the questions.

    Args:
        uuid (str):
        obj_uuid (str):
        body (AnswerFileUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AnswerFileUploadResponse, Any]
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
    body: AnswerFileUploadRequest,
) -> Response[Union[AnswerFileUploadResponse, Any]]:
    """Upload one file for a file question the call offering asks of this resource request, apart from the
    answers, for resource_submit_answers to name by the stored_file_id returned. Open to whoever may
    answer the questions.

    Args:
        uuid (str):
        obj_uuid (str):
        body (AnswerFileUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AnswerFileUploadResponse, Any]]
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
    body: AnswerFileUploadRequest,
) -> Union[AnswerFileUploadResponse, Any]:
    """Upload one file for a file question the call offering asks of this resource request, apart from the
    answers, for resource_submit_answers to name by the stored_file_id returned. Open to whoever may
    answer the questions.

    Args:
        uuid (str):
        obj_uuid (str):
        body (AnswerFileUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AnswerFileUploadResponse, Any]
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            obj_uuid=obj_uuid,
            client=client,
            body=body,
        )
    ).parsed
