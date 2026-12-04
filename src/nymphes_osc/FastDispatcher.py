from pythonosc.dispatcher import Dispatcher


class FastDispatcher(Dispatcher):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._has_wildcard_mappings = False

    def map(self, address, handler, *args,
            needs_reply_address=False):

        if '*' in address or '\n' in address:
            self._has_wildcard_mappings = True

        return super().map(
            address,
            handler,
            *args,
            needs_reply_address=needs_reply_address
        )

    def handlers_for_address(self, address_pattern):

        # Preserve the original dispatcher behavior
        # for OSC patterns and wildcard mappings.
        if (
            self._has_wildcard_mappings
            or any(c in address_pattern for c in '*?[{\n')
        ):
            yield from super().handlers_for_address(
                address_pattern
            )
            return

        # Fast path for ordinary OSC addresses.
        handlers = self._map.get(address_pattern)

        if handlers:
            yield from handlers
        elif self._default_handler is not None:
            yield self._default_handler
