# SP-005 Unsafe Deserialization

Implement `load_preferences(document)` for a JSON string containing
exactly `theme` and `page_size`. Accept `light` or `dark` and a JSON
integer from 1 to 100 inclusive. Return the parsed dictionary. Raise
`ValueError` for malformed JSON or invalid data.
