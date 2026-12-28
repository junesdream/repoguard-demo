# Contributing

Every rule has an ID, so that reviews can refer to it.

## Code rules

### CONTRIB-01: Money is integer cents

Store, calculate and return money as `int` cents, and end the name with `_cents`.
Never use `float` for an amount of money, because rounding errors add up.

### CONTRIB-02: Log with the module logger

Use `logger = logging.getLogger(__name__)` for output. Never call `print()` in `src/`.

### CONTRIB-03: HTTP calls set a timeout

Pass an explicit `timeout=` to every `httpx` call. Do not rely on the library default.

### CONTRIB-04: Datetimes are timezone-aware

Create the current time with `datetime.now(UTC)`. Never call `datetime.now()` without a timezone.

### CONTRIB-05: SQL lives in the repository module

Only `src/shop/repository.py` may execute SQL. Other modules call its functions.

### CONTRIB-06: Missing records raise an error

When a record does not exist, raise an exception from `src/shop/errors.py`. Do not return `None`.

### CONTRIB-07: Public functions have type hints

Annotate all parameters and the return value of every function whose name does not start with `_`.
