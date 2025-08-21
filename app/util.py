# This module integrates SurrealDB's `RecordID` type with Pydantic v2 models.
# It provides:
# 1) A serializer and validator so Pydantic can seamlessly (de)serialize RecordIDs
#    from strings like "table:identifier", dicts, or actual `RecordID` instances.
# 2) An Annotated type `RecordIDAnnotated` you can use in Pydantic fields to get
#    the JSON Schema, serialization, and validation behavior in one place.
# 3) A mixin `DBDictMixin` that turns a Pydantic model into a DB-friendly dict:
#    - drops the model's `id` field (so only the record body is left)
#    - ensures any RecordID fields remain proper `RecordID` objects instead of
#      being serialized to strings (useful when sending to SurrealDB SDKs/clients).

from typing import Annotated
from pydantic import BaseModel, WithJsonSchema, PlainSerializer, PlainValidator
from surrealdb import RecordID


def serialize_record_id(obj: RecordID):
    # Convert a RecordID to its canonical "table_name:id" string form.
    # This is used by Pydantic when exporting/serializing the model.
    return f'{obj.table_name}:{obj.id}'


def validate_record_id(value):
    # Accept several input shapes and normalize them to a `RecordID`:
    # - If it's already a RecordID, pass it through.
    # - If it's a dict, rename 'id' to 'identifier' to match the RecordID ctor
    #   signature expected by the SurrealDB client, then construct RecordID.
    # - If it's a string like "table:identifier", parse it with RecordID.parse().
    # Otherwise, raise a TypeError so Pydantic can surface a validation error.
    if isinstance(value, RecordID):
        return value
    if isinstance(value, dict):
        value = dict(value)
        if 'id' in value:
            value['identifier'] = value.pop('id')
        return RecordID(**value)
    if isinstance(value, str):
        return RecordID.parse(value)
    raise TypeError(f'Cannot parse RecordID from value: {value!r}')


# A reusable Annotated type for Pydantic fields that:
# - Advertises a JSON schema (object with table_name + id) for OpenAPI/docs.
# - Serializes RecordID -> "table:id" string via `serialize_record_id`.
# - Validates/coerces inputs via `validate_record_id`.
RecordIDAnnotated = Annotated[
    RecordID,
    WithJsonSchema(
        {
            'type': 'object',
            'properties': {'table_name': {'type': 'string'}, 'id': {'type': 'string'}},
            'required': ['table_name', 'id'],
        }
    ),
    PlainSerializer(serialize_record_id),
    PlainValidator(validate_record_id),
]


class DBDictMixin:
    def to_db_dict(self: BaseModel) -> dict[str, object]:
        # Build a mapping of fields that are RecordIDs so we can force them back
        # to actual RecordID instances in the final dict. This counters the
        # effect of Pydantic serialization (which would turn them into strings).
        record_id_fields = {}
        for field in self.__class__.model_fields:
            value = getattr(self, field)
            if isinstance(value, RecordID):
                # Add the RecordID to the mapping
                record_id_fields[field] = RecordID(value.table_name, value.id)

        # Start with the standard Pydantic dump (a plain dict).
        data = self.model_dump()
        try:
            # Remove the model-level id so the returned dict represents the
            # document body only.
            data.pop('id')
        except KeyError:
            # If there is no id field on the model, ignore.
            pass

        # Add mapped RecordID values to the data
        data.update(record_id_fields)
        return data
