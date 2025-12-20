from rest_framework import renderers
import json


class UserRenderer(renderers.JSONRenderer):
    """
    Custom JSON Renderer.

    Why do we use a custom renderer?
    --------------------------------
    Django REST Framework by default returns different response formats
    for success and error responses.

    Example:
    - Success response → { "id": 1, "email": "user@example.com" }
    - Error response   → { "email": ["This field is required."] }

    This inconsistency makes it difficult for frontend applications
    (React, Angular, Mobile apps) to handle API responses uniformly.

    Purpose of UserRenderer:
    ------------------------
    This renderer enforces a **consistent response structure** by:
      ✔ Wrapping validation errors inside an "errors" key
      ✔ Returning clean JSON responses
      ✔ Making frontend error handling predictable

    Example Output:
    ---------------
    Success:
        {
            "email": "user@example.com",
            "name": "Deepika"
        }

    Error:
        {
            "errors": {
                "email": ["This field is required."]
            }
        }

    When should we use this?
    ------------------------
    - In authentication APIs (login, register)
    - When frontend expects consistent JSON structure
    - When building public REST APIs
    """

    charset = 'utf-8'

    def render(self, data, accepted_media_type=None, renderer_context=None):
        """
        Overrides the default render method to customize
        how API responses are returned as JSON.
        """
        response = ''

        # If serializer returns validation errors
        if 'ErrorDetail' in str(data):
            response = json.dumps({'errors': data})
        else:
            response = json.dumps(data)

        return response
