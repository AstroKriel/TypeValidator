## { MODULE

##
## === HELPERS
##


def _describe_error(
    error: BaseException,
) -> str:
    """Return the message of `error`, led by its type where the message alone says too little."""
    type_name = type(error).__name__
    if isinstance(error, KeyError) and (len(error.args) == 1):
        ## the text of a KeyError is only the key, in quotes, with any line break shown as `\n`
        return f"{type_name}: {error.args[0]}"
    error_text = str(error).strip()
    if error_text == "":
        return type_name
    else:
        return error_text


##
## === FUNCTIONS
##


def add_context(
    *,
    context: str,
    caused_by: BaseException,
) -> str:
    """
    Return the message for an error that is raised from `caused_by`: `context`, then the message of `caused_by`.

    The message of `caused_by` starts on a line of its own, after `caused by: `, so every level that adds its
    context puts one more line on top. `context` says only what this level knows, e.g. what it was doing.
    """
    return f"{context}\ncaused by: {_describe_error(caused_by)}"


## } MODULE
