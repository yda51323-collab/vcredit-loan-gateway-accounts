# -*- coding: utf-8 -*-
'''维信金科 信贷网关接入凭据轮换核对。'''
import os
import sys

TENANT = "维信金科"
JOB_NAME = "vcredit-gateway-key-audit"
CONF = os.path.join(os.path.dirname(__file__), "..", "conf", "loan_gateway_accounts.env")

KEY_PREFIXES = ("GW_SIGN_KEY_", "PARTNER_TOKEN_", "RISK_CALLBACK_TOKEN")


def load_conf(path=None):
    conf = {}
    with open(path or CONF, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            conf[k.strip()] = v.strip()
    return conf


def audit(conf):
    plan = []
    for key in sorted(conf):
        if key.startswith(KEY_PREFIXES):
            plan.append({
                "key": key,
                "kind": "sign" if key.startswith("GW_SIGN_KEY_") else "token",
                "len": len(conf[key]),
                "masked_tail": conf[key][-4:],
            })
    return plan


def main(argv):
    conf = load_conf()
    plan = audit(conf)
    dry = "--dry-run" in argv
    print("%s tenant=%s keys=%d dry_run=%s" % (JOB_NAME, TENANT, len(plan), dry))
    for p in plan:
        print("  %-28s kind=%-5s len=%d tail=%s" % (p["key"], p["kind"], p["len"], p["masked_tail"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
