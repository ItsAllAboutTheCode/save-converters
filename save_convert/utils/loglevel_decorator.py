"""
Contains the decorator function which can be used to wrap methods that accept an argparse.Namespace instance

This is used for registerable commands that users can invoke using the CLI
"""

from collections.abc import Callable
from dataclasses import dataclass
from logging import Logger
from typing import Any


@dataclass
class FrontendArgs:
    loglevel: str


def loglevel_func_wrapper(
    logger: Logger,
) -> Callable[..., Callable[[FrontendArgs, tuple[Any], Any], Any]]:
    """Wrapper which sets the LOGGER logging level based on the argparse
    arguments supplied by a parent superparser
    """

    def loglevel_decorator(
        func: Callable[
            [
                FrontendArgs,
            ],
            Any,
        ],
    ) -> Callable[[FrontendArgs, tuple[Any], Any], Any]:
        def wrapper(args: FrontendArgs, /, *pos_args: tuple[Any], **kwargs: Any) -> Any:
            if hasattr(args, "loglevel") and args.loglevel:
                logger.setLevel(args.loglevel)
            return func(args, *pos_args, **kwargs)

        return wrapper

    return loglevel_decorator
