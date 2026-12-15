from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.answer_file_upload_request import AnswerFileUploadRequest
from ...models.answer_file_upload_response import AnswerFileUploadResponse
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: AnswerFileUploadRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/openportal-unmanaged-projects/{uuid}/upload_answer_file/",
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
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: AnswerFileUploadRequest,
) -> Response[Union[AnswerFileUploadResponse, Any]]:
    """Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers. The file is checked
    against the question's allowed types, MIME types, size and page limits. The entry returned (name,
    size, mime_type, stored_file_id) is sent in the answer to that question with submit_answers, by the
    same user, to this checklist. Of the caller's uploads to the question that no saved answer names,
    only as many as one answer may hold (limit) are kept, the newest: the earlier ones are deleted and
    listed in discarded, and submit_answers refuses them. A file no answer names is deleted after a few
    days.

    Args:
        uuid (UUID):
        body (AnswerFileUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AnswerFileUploadResponse, Any]]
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
    body: AnswerFileUploadRequest,
) -> Union[AnswerFileUploadResponse, Any]:
    """Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers. The file is checked
    against the question's allowed types, MIME types, size and page limits. The entry returned (name,
    size, mime_type, stored_file_id) is sent in the answer to that question with submit_answers, by the
    same user, to this checklist. Of the caller's uploads to the question that no saved answer names,
    only as many as one answer may hold (limit) are kept, the newest: the earlier ones are deleted and
    listed in discarded, and submit_answers refuses them. A file no answer names is deleted after a few
    days.

    Args:
        uuid (UUID):
        body (AnswerFileUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AnswerFileUploadResponse, Any]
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
    body: AnswerFileUploadRequest,
) -> Response[Union[AnswerFileUploadResponse, Any]]:
    """Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers. The file is checked
    against the question's allowed types, MIME types, size and page limits. The entry returned (name,
    size, mime_type, stored_file_id) is sent in the answer to that question with submit_answers, by the
    same user, to this checklist. Of the caller's uploads to the question that no saved answer names,
    only as many as one answer may hold (limit) are kept, the newest: the earlier ones are deleted and
    listed in discarded, and submit_answers refuses them. A file no answer names is deleted after a few
    days.

    Args:
        uuid (UUID):
        body (AnswerFileUploadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AnswerFileUploadResponse, Any]]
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
    body: AnswerFileUploadRequest,
) -> Union[AnswerFileUploadResponse, Any]:
    """Upload one file for a FILE or MULTIPLE_FILES question, apart from the answers. The file is checked
    against the question's allowed types, MIME types, size and page limits. The entry returned (name,
    size, mime_type, stored_file_id) is sent in the answer to that question with submit_answers, by the
    same user, to this checklist. Of the caller's uploads to the question that no saved answer names,
    only as many as one answer may hold (limit) are kept, the newest: the earlier ones are deleted and
    listed in discarded, and submit_answers refuses them. A file no answer names is deleted after a few
    days.

    Args:
        uuid (UUID):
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
            client=client,
            body=body,
        )
    ).parsed
