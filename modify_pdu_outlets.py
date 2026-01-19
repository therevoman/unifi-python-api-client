#!/usr/bin/env python3

"""
Python example: modify SmartPower PDU outlet(s)

Usage:

python3 modify_unifipower_pdu_outlet.py OUTLET_INDEX [OUTLET_INDEX ...] on|off

Examples:

python3 modify_unifipower_pdu_outlet.py 0 true
python3 modify_unifipower_pdu_outlet.py 0 1 3 on
python3 modify_unifipower_pdu_outlet.py 3 off
"""

import json
import sys
import argparse
import requests
from urllib.parse import urljoin
import urllib3

import config

# Disable SSL warnings (to match the PHP client default behavior)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def str_to_bool(value: str) -> bool:
    val = value.lower()
    if val in ("true", "1", "yes", "y", "on"):
        return True
    if val in ("false", "0", "no", "n", "off"):
        return False
    raise argparse.ArgumentTypeError(f"Invalid boolean value: {value}")


class UniFiClient:
    def __init__(self, base_url, username, password, site="default", verify_ssl=False, debug=False):
        self.base_url = base_url.rstrip("/")
        self.username = username
        self.password = password
        self.site = site
        self.verify_ssl = verify_ssl
        self.debug = debug

        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def _log(self, msg):
        if self.debug:
            print(f"[DEBUG] {msg}", file=sys.stderr)

    def _url(self, path):
        return urljoin(self.base_url + "/", path.lstrip("/"))

    def login(self):
        login_data = {
            "username": self.username,
            "password": self.password,
            "rememberMe": True
        }

        self._log(f"Login data: {login_data}")

        # UniFi OS login
        resp = self.session.post(
            self._url("/api/auth/login"),
            data=json.dumps(login_data),
            verify=self.verify_ssl
        )

        if resp.status_code == 200:
            # capture CSRF token header if present
            token = resp.headers.get("X-Csrf-Token")
            if token:
                self.session.headers["X-Csrf-Token"] = token
            return True

        # Classic controller login
        resp = self.session.post(
            self._url("/api/login"),
            data=json.dumps(login_data),
            verify=self.verify_ssl
        )

        if resp.status_code == 200:
            token = resp.headers.get("X-Csrf-Token")
            if token:
                self.session.headers["X-Csrf-Token"] = token
            return True

        raise RuntimeError(f"Login failed: HTTP {resp.status_code} - {resp.text}")

    def get_device_by_mac(self, device_mac):
        """
        Return a single device dict matching the given MAC, regardless of type.
        """
        url = self._url(f"/proxy/network/api/s/{self.site}/stat/device")
        norm = device_mac.lower().replace(":", "").replace("-", "")
        payload = {
            "macs": [norm]
        }
        resp = self.session.get(url, data=json.dumps(payload), verify=self.verify_ssl)
        resp.raise_for_status()
        data = resp.json().get("data", [])
        self._log(f"devices: {data}")
        return data[0] if data else None

    def set_device_settings(self, device_id, payload):
        if not device_id:
            raise RuntimeError("Device has no id, cannot update")
        self._log(f"device_id: {device_id}")
        url = self._url(f"/proxy/network/api/s/{self.site}/rest/device/{device_id}")
        resp = self.session.put(url, data=json.dumps(payload), verify=self.verify_ssl)
        if resp.status_code not in (200, 202):
            raise RuntimeError(f"Failed to update device: HTTP {resp.status_code} - {resp.text}")
        return resp.json()


def main():
    parser = argparse.ArgumentParser(
        description="Modify one or more UniFi SmartPower PDU outlets."
    )

    # One or more outlet indices
    parser.add_argument(
        "OUTLET_INDEX",
        type=int,
        nargs="+",
        help="Index(es) of the outlet(s) to modify."
    )

    # New state (on/off) as last argument
    parser.add_argument(
        "NEW_OUTLET_RELAY_STATE",
        choices=["on", "off"],
        help="New relay state for the outlet(s)."
    )

    args = parser.parse_args()

    # All but the last positional are outlet indices because of nargs="+"
    outlet_indices = args.OUTLET_INDEX
    new_relay_state = str_to_bool(args.NEW_OUTLET_RELAY_STATE)

    client = UniFiClient(
        base_url=config.CONTROLLER_URL,
        username=config.USERNAME,
        password=config.PASSWORD,
        site=config.SITE,
        verify_ssl=config.VERIFY_SSL,
        debug=config.DEBUG,
    )

    # Simple retry as in original
    try:
        client.login()
    except Exception as e:
        print(f"Login failed try again: {e}", file=sys.stderr)
        try:
            client.login()
        except Exception as e2:
            print(f"Login failed: {e2}", file=sys.stderr)
            sys.exit(1)

    pdu = client.get_device_by_mac(config.PDU_MAC)
    if not pdu:
        print(f"No device with MAC {config.PDU_MAC} found.")
        sys.exit(1)

    outlet_overrides = pdu.get("outlet_overrides") or []

    # Validate indices against the length of overrides
    max_index = len(outlet_overrides) - 1
    invalid = [idx for idx in outlet_indices if idx < 0 or idx > max_index]
    if invalid:
        print(
            f"PDU has {len(outlet_overrides)} outlets, "
            f"invalid index/indices: {invalid}",
            file=sys.stderr,
        )
        sys.exit(1)

    # Apply new state to each requested index
    indices_set = set(outlet_indices)
    for o in outlet_overrides:
        if o.get("index") in indices_set:
            o["relay_state"] = bool(new_relay_state)

    payload = {
        "outlet_overrides": outlet_overrides
    }

    try:
        client.set_device_settings(pdu.get("device_id"), payload)
    except Exception as e:
        print(f"Failed to update outlet(s): {e}", file=sys.stderr)
        sys.exit(1)

    print(f"Successfully updated outlets {sorted(indices_set)} to {new_relay_state}.")


if __name__ == "__main__":
    main()
