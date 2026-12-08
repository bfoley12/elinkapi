import re

from .exceptions import (
    BadRequestException,
    ConflictException,
    ForbiddenException,
    NotFoundException,
    ServerException,
    UnauthorizedException,
)


class Validation:
    ROR_ID_PATTERN = re.compile(
        r"^(?:(?:(http(s?)://)?(?:ror\.org\/)))?(0[a-hj-km-np-tv-z|0-9]{6}[0-9]{2})$"
    )

    @classmethod
    def handle_response(self, response):
        """Evaluates the response and selects the appropriate action based on
        the status code

        Arguments:
            response -- response from E-Link 2.0

        Raises:
            UnauthorizedException: API token not provided with request
            ForbiddenException: User is not allowed to access resource, or user authorization failure
            NotFoundException: Requested object could not be found
            ConflictException: Resource already exists, usually duplicate media submission
            BadRequestException: Issue with the submitted json, see error message for details
            ServerException: Unknown error, for backend service failure

        Returns:
            Either the successful response or the appropriate exception is raised
        """
        if response.status_code in [200, 201, 204]:
            return response
        elif response.status_code == 400:
            raise BadRequestException(
                response.text if response.text else "Bad request or validation error."
            )
        elif response.status_code == 401:
            raise UnauthorizedException("No user account information supplied.")
        elif response.status_code == 403:
            raise ForbiddenException(
                response.text if response.text else "Access denied."
            )
        elif response.status_code == 404:
            raise NotFoundException(
                response.text if response.text else "Resource not on file."
            )
        elif response.status_code == 409:
            raise ConflictException(
                "Conflict, URL or file is already associated with this record."
            )
        else:  # 500
            raise ServerException(
                "ELINK service is not available or unknown connection error."
            )
