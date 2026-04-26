from httpx import AsyncClient, Response

from typing import Any, Dict, Optional


class ApiClient:
    def __init__(self, client: AsyncClient):
        self.client: AsyncClient = client

    def _log_error(self, method, url, expected_status, res, data, headers):
        print(f'\nMETHOD: {method}')
        print(f'URL: {url}')
        print(f'EXPECTED_STATUS_CODE: {expected_status}')
        print(f'CURRENT_STATUS_CODE: {res.status_code}')
        print(f'DATA: {data}')
        print(f'HEADERS: {headers}')
        print(f'RESPONSE text: {res.text}')
        print(f'RESPONSE json: {res.json()}\n')

    async def get(
        self,
        url: str,
        expected_status: Optional[int] = 200,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, Any]] = None,
    ) -> Response:
        res: Response = await self.client.get(url=url, params=params, headers=headers)

        if res.status_code != expected_status:
            self._log_error('GET', url, expected_status, res, params, headers)

        return res

    async def post(
        self,
        url: str,
        expected_status: Optional[int] = 200,
        data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, Any]] = None,
        is_log: bool = False,
    ) -> Response:
        res: Response = await self.client.post(url=url, json=data, params=params, headers=headers)

        if res.status_code != expected_status or is_log:
            self._log_error('POST', url, expected_status, res, data, headers)

        return res

    async def put(
        self,
        url: str,
        expected_status: Optional[int] = 200,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, Any]] = None,
    ) -> Response:
        res: Response = await self.client.put(url=url, data=data, headers=headers)

        if res.status_code != expected_status:
            self._log_error('PUT', url, expected_status, res, data, headers)

        return res

    async def patch(
        self,
        url: str,
        expected_status: Optional[int] = 200,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, Any]] = None,
    ) -> Response:
        res: Response = await self.client.patch(url=url, json=data, headers=headers)

        if res.status_code != expected_status:
            self._log_error('PATCH', url, expected_status, res, data, headers)

        return res

    async def delete(
        self,
        url: str,
        expected_status: Optional[int] = 200,
        headers: Optional[Dict] = None,
        data: Optional[Dict[str, Any]] = None,
        is_log: bool = False,
        **kwargs,
    ) -> Response:
        res: Response = await self.client.request(method='DELETE', url=url, headers=headers, json=data, **kwargs)

        if res.status_code != expected_status or is_log:
            self._log_error('DELETE', url, expected_status, res, data, headers)

        return res
