"""Command-line interface. All output is English."""

import argparse
import json
import sys

from . import APIError, Client, OPERATIONS, StateTimeout, TransportError


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", help="External private YAML or JSON configuration; required for API calls")
    parser.add_argument("--server", help="Override configured server identifier")
    parser.add_argument("--tail", type=int, default=150, help="Console lines (1-1000)")
    parser.add_argument("operation", choices=("operations", "servers", "status", "logs", "start", "stop", "restart"))
    args = parser.parse_args()
    try:
        if args.operation == "operations":
            print(json.dumps(OPERATIONS, indent=2))
            return 0
        if not args.config:
            parser.error("--config is required for API calls")
        with Client.from_config(args.config) as client:
            if args.operation == "servers":
                result = client.list_servers()
            else:
                server = client.server(args.server)
                if args.operation == "status":
                    result = {"state": server.state()}
                elif args.operation == "logs":
                    result = server.console(args.tail)
                else:
                    server.power(args.operation)
                    result = {"signal": args.operation, "accepted": True, "state_confirmed": False}
            print(json.dumps(result, indent=2))
    except (APIError, TransportError, StateTimeout, ValueError, OSError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    return 0
