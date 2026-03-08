import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mtool",
        description="CLI package scaffold with subcommands.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    greet_parser = subparsers.add_parser("greet", help="Print a greeting.")
    greet_parser.add_argument(
        "name",
        nargs="?",
        default="world",
        help="Name to greet.",
    )

    subparsers.add_parser("version", help="Print version and exit.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "version":
        from . import __version__

        print(__version__)
        return

    if args.command == "greet":
        print(f"Hello, {args.name}!")
        return

    parser.error(f"Unknown command: {args.command}")


if __name__ == "__main__":
    main()
