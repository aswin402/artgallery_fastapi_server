# File Upload Implementation

This document describes the changes made to fix and improve the image upload functionality in the Art Gallery FastAPI server.

## Recent Troubleshooting & Fixes

### 1. Unified Multipart/Form-Data Endpoint
Previously, creating an art record and uploading an image required two separate steps. Sending binary data to a JSON endpoint caused a `422 Unprocessable Entity` error.
- **Problem**: Sending an image file to an endpoint expecting `application/json` resulted in validation failure.
- **Fix**: Modified the `POST /art/` endpoint to accept both art details (as Form fields) and an optional image file (as a Multipart file) in a single request.
- **Prevention**: Use `ArtCreateForm` (a class-based dependency) to handle form-data validation alongside file uploads.

### 2. Exception Handling & Binary Data
When validation failed on a request containing binary data, the server crashed while trying to generate the error response.
- **Problem 1**: `TypeError: Object of type bytes is not JSON serializable` occurred because Pydantic's `RequestValidationError` contained raw bytes from the failed request.
- **Problem 2**: `UnicodeDecodeError` occurred when the error handler tried to decode binary image data as UTF-8 text.
- **Fix**: Updated `validation_exception_handler` in [./app/exceptions/handlers.py](./app/exceptions/handlers.py) to:
    1. Use `jsonable_encoder` to ensure the response is serializable.
    2. Sanitize error details by replacing undecodable binary input with a `<binary data>` placeholder.
- **Prevention**: Always sanitize raw request input in global exception handlers, especially when dealing with multipart/form-data.

### 3. Database Schema Flexibility
- **Problem**: The `image` field was initially non-nullable, preventing record creation without an immediate image.
- **Fix**: Modified the `Art` model and Pydantic schemas to make the `image` field nullable and increased its length to 255 characters to accommodate longer URLs.

## Implementation Details

### Art Creation (Unified)
- **Route**: `POST /art/`
- **Content-Type**: `multipart/form-data`
- **Fields**: `artname` (Form), `artist` (Form), `price` (Form), `image` (File, Optional)

### Image Upload (Separate)
- **Route**: `POST /art/{art_id}/image`
- **Content-Type**: `multipart/form-data`
- **Field**: `image` (File, Required)

## File Structure
- **Upload Directory**: `uploads/` (at project root)
- **Service Logic**: [./app/services/image_service.py](./app/services/image_service.py)
- **Route Handler**: [./app/routes/art_route.py](./app/routes/art_route.py)
- **Schemas**: [./app/schemas/art_schema.py](./app/schemas/art_schema.py)
- **Exception Handlers**: [./app/exceptions/handlers.py](./app/exceptions/handlers.py)
