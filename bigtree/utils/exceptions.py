from functools import wraps
from typing import Any, Callable, TypeVar
from warnings import warn

T = TypeVar("T")


class TreeError(Exception):
    """Generic tree exception"""

    pass


class LoopError(TreeError):
    """Error during node creation"""

    pass


class CorruptedTreeError(TreeError):
    """Error during node creation"""

    pass


class DuplicatedNodeError(TreeError):
    """Error during tree creation"""

    pass


class NotFoundError(TreeError):
    """Error during tree pruning or modification"""

    pass


class SearchError(TreeError):
    """Error during tree search"""

    pass


def safe_action(func: Callable[..., None]) -> Callable[..., None]:  # pragma: no cover
    """
    This is a decorator for studio which performs safe actions and raises error in notify pop-up.
    """

    @wraps(func)
    def wrapper(self: Any, *args: Any, **kwargs: Any) -> None:
        try:
            return func(self, *args, **kwargs)
        except Exception as e:
            self.notify(
                str(e),
                title=type(e).__name__,
                severity="error",
            )

    return wrapper


def deprecated(
    alias: str,
) -> Callable[[Callable[..., T]], Callable[..., T]]:  # pragma: no cover
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        """
        This is a decorator which can be used to mark functions as deprecated. It will raise a DeprecationWarning when
        the function is used. Source: https://stackoverflow.com/a/30253848
        """

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> T:
            warn(
                f"{func.__name__} is going to be deprecated, use {alias} instead",
                category=FutureWarning,
                stacklevel=2,
            )
            return func(*args, **kwargs)

        return wrapper

    return decorator


def optional_dependencies_image(
    package_name: str = "",
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        """
        This is a decorator which can be used to import optional image dependency. It will raise an ImportError if the
        module is not found.
        """

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> T:
            if not package_name or package_name == "pydot":
                try:
                    import pydot  # noqa: F401
                except ImportError:  # pragma: no cover
                    raise ImportError(
                        "pydot not available. Please perform a\n\n"
                        "pip install 'bigtree[image]'\n\nto install required dependencies"
                    ) from None
            if not package_name or package_name == "Pillow":
                try:
                    from PIL import Image, ImageDraw, ImageFont  # noqa: F401
                except ImportError:  # pragma: no cover
                    raise ImportError(
                        "Pillow not available. Please perform a\n\n"
                        "pip install 'bigtree[image]'\n\nto install required dependencies"
                    ) from None
            return func(*args, **kwargs)

        return wrapper

    return decorator


def optional_dependencies_matplotlib(
    func: Callable[..., T],
) -> Callable[..., T]:  # pragma: no cover
    """
    This is a decorator which can be used to import optional matplotlib dependency. It will raise an ImportError if the
    module is not found.
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        try:
            import matplotlib.pyplot as plt  # noqa: F401
        except ImportError:
            raise ImportError(
                "matplotlib not available. Please perform a\n\n"
                "pip install 'bigtree[matplotlib]'\n\nto install required dependencies"
            ) from None
        return func(*args, **kwargs)

    return wrapper


def optional_dependencies_pandas(
    func: Callable[..., T],
) -> Callable[..., T]:  # pragma: no cover
    """
    This is a decorator which can be used to import optional pandas dependency. It will raise an ImportError if the
    module is not found.
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        try:
            import pandas as pd  # noqa: F401
        except ImportError:
            raise ImportError(
                "pandas not available. Please perform a\n\n"
                "pip install 'bigtree[pandas]'\n\nto install required dependencies"
            ) from None
        return func(*args, **kwargs)

    return wrapper


def optional_dependencies_polars(
    func: Callable[..., T],
) -> Callable[..., T]:  # pragma: no cover
    """
    This is a decorator which can be used to import optional polars dependency. It will raise an ImportError if the
    module is not found.
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        try:
            import polars as pl  # noqa: F401
        except ImportError:
            raise ImportError(
                "polars not available. Please perform a\n\n"
                "pip install 'bigtree[polars]'\n\nto install required dependencies"
            ) from None
        return func(*args, **kwargs)

    return wrapper


def optional_dependencies_query(
    func: Callable[..., T],
) -> Callable[..., T]:  # pragma: no cover
    """
    This is a decorator which can be used to import optional lark dependency. It will raise an ImportError if the
    module is not found.
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        try:
            import lark  # noqa: F401
        except ImportError:
            raise ImportError(
                "lark not available. Please perform a\n\n"
                "pip install 'bigtree[query]'\n\nto install required dependencies"
            ) from None
        return func(*args, **kwargs)

    return wrapper


def optional_dependencies_rich(
    func: Callable[..., T],
) -> Callable[..., T]:  # pragma: no cover
    """
    This is a decorator which can be used to import optional rich dependency. It will raise an ImportError if the
    module is not found.
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        try:
            import rich  # noqa: F401
        except ImportError:
            raise ImportError(
                "rich not available. Please perform a\n\n"
                "pip install 'bigtree[rich]'\n\nto install required dependencies"
            ) from None
        return func(*args, **kwargs)

    return wrapper


def optional_dependencies_studio(
    func: Callable[..., T],
) -> Callable[..., T]:  # pragma: no cover
    """
    This is a decorator which can be used to import optional textual dependency. It will raise an ImportError if the
    module is not found.
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        try:
            import textual  # noqa: F401
        except ImportError:
            raise ImportError(
                "textual not available. Please perform a\n\n"
                "pip install 'bigtree[studio]'\n\nto install required dependencies"
            ) from None
        return func(*args, **kwargs)

    return wrapper


def optional_dependencies_vis(
    func: Callable[..., T],
) -> Callable[..., T]:  # pragma: no cover
    """
    This is a decorator which can be used to import optional pyvis dependency. It will raise an ImportError if the
    module is not found.
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        try:
            import pyvis  # noqa: F401
        except ImportError:
            raise ImportError(
                "pyvis not available. Please perform a\n\n"
                "pip install 'bigtree[vis]'\n\nto install required dependencies"
            ) from None
        return func(*args, **kwargs)

    return wrapper


def optional_dependencies_ipython(
    func: Callable[..., T],
) -> Callable[..., T]:  # pragma: no cover
    """
    This is a decorator which can be used to import optional pyvis dependency. It will raise an ImportError if the
    module is not found.
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        try:
            from IPython.display import HTML, display  # noqa: F401
        except ImportError:
            raise ImportError(
                "IPython not available. Please perform a\n\n"
                "pip install IPython\n\nto install required dependencies"
            ) from None
        return func(*args, **kwargs)

    return wrapper
