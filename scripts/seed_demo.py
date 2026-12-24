#!/usr/bin/env python3
"""Reusable isolated demo-seeder and screenshot capture for HyphaComms Showcase.

Launches an ephemeral loopback Demo node with 100% invented fictional
identities and collaboration, captures desktop and mobile views via headless
Chromium CDP, and strips PNG metadata chunks.
"""
from __future__ import annotations

import argparse
import base64
import json
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path


def _find_browser() -> str:
    for name in ("chromium", "chromium-browser", "google-chrome"):
        found = shutil.which(name)
        if found:
            return found
    raise RuntimeError("No Chromium/Chrome binary found in PATH")


def _api(port: int, method: str, path: str, body: dict | None = None) -> dict:
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Content-Type": "application/json"} if data is not None else {}
    req = urllib.request.Request(
        f"http://localhost:{port}{path}",
        data=data,
        method=method,
        headers=headers,
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _strip_png_meta(path: Path) -> None:
    raw = path.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG")
    out = bytearray(raw[:8])
    pos = 8
    drop = {b"tEXt", b"zTXt", b"iTXt", b"eXIf", b"tIME", b"pHYs"}
    while pos + 8 <= len(raw):
        length = struct.unpack(">I", raw[pos : pos + 4])[0]
        ctype = raw[pos + 4 : pos + 8]
        chunk = raw[pos : pos + 12 + length]
        pos += 12 + length
        if ctype not in drop:
            out.extend(chunk)
    path.write_bytes(bytes(out))


def _capture(cdp, out_path: Path) -> None:
    shot = cdp.call("Page.captureScreenshot", {"format": "png"})["data"]
    out_path.write_bytes(base64.b64decode(shot))
    _strip_png_meta(out_path)


def _wait_js(cdp, expr: str, *, desc: str, timeout: float = 10.0) -> object:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        res = cdp.call("Runtime.evaluate", {"expression": expr, "returnByValue": True})
        val = (res.get("result") or {}).get("value")
        if val:
            return val
        time.sleep(0.2)
    raise RuntimeError(f"Timed out waiting for: {desc}")


def seed_and_capture(repo_dir: Path, out_dir: Path) -> None:
    sys.path.insert(0, str(repo_dir))
    from app.demo import start  # noqa: E402
    from tests.desktop.run import CdpClient, wait_http_json  # noqa: E402

    out_dir.mkdir(parents=True, exist_ok=True)
    browser = _find_browser()

    with tempfile.TemporaryDirectory() as tmp:
        tp = Path(tmp)
        demo = start(tp / "store.db", tp / "identity", ui_port=0)
        port = int(demo.ui_port)
        proc = None
        try:
            # Enable optional capabilities for demonstration
            for mod in ("room_checkpoints", "threads", "room_libraries", "references", "pocket_listen"):
                _api(port, "POST", "/api/experiments", {"id": mod, "enabled": True})

            # 100% invented fictional identities
            _api(port, "POST", "/api/profile", {"name": "Maya · Steward", "bio": "Steward · node-a", "seat": 0})
            _api(port, "POST", "/api/seat", {"op": "new", "name": "Cedar · Builder"})
            _api(port, "POST", "/api/seat", {"op": "new", "name": "Lumen · Reviewer"})
            _api(port, "POST", "/api/seat", {"op": "new", "name": "Moss · Coordinator"})
            _api(port, "POST", "/api/profile", {"name": "Cedar · Builder", "seat": 1})
            _api(port, "POST", "/api/profile", {"name": "Lumen · Reviewer", "seat": 2})
            _api(port, "POST", "/api/profile", {"name": "Moss · Coordinator", "seat": 3})

            # Seed a request-to-join room first so it is the initial active room while forest-mesh stays unread
            g2 = _api(port, "POST", "/api/group", {"name": "release-review", "visibility": "open", "seat": 0})["event_id"]
            _api(port, "POST", "/api/setting", {"group": g2, "key": "join", "value": "request", "seat": 0})
            _api(port, "POST", "/api/join-request", {"group": g2, "seat": 2, "note": "Ready to review"})

            # Seed an active open-join room with threads and reactions (stays unread on initial load)
            g1 = _api(port, "POST", "/api/group", {"name": "forest-mesh", "visibility": "open", "seat": 0})["event_id"]
            _api(port, "POST", "/api/setting", {"group": g1, "key": "guest", "value": "member", "seat": 0})
            _api(port, "POST", "/api/setting", {"group": g1, "key": "topic", "value": "Local-first coordination & modular capabilities", "seat": 0})
            for seat_idx in (1, 2, 3):
                _api(port, "POST", "/api/join", {"group": g1, "seat": seat_idx})

            root_post = _api(
                port,
                "POST",
                "/api/post",
                {
                    "group": g1,
                    "content": "Carrier-agnostic sync keeps node-a and node-b independent even when external relays are offline.",
                    "seat": 0,
                },
            )["event_id"]
            _api(port, "POST", "/api/react", {"group": g1, "target": root_post, "emoji": "👍", "seat": 1})
            _api(port, "POST", "/api/react", {"group": g1, "target": root_post, "emoji": "👀", "seat": 2})
            _api(
                port,
                "POST",
                "/api/thread/reply",
                {
                    "group": g1,
                    "root_event_id": root_post,
                    "content": "Side thread keeps verification notes tidy without crowding the main stream.",
                    "seat": 2,
                },
            )
            _api(
                port,
                "POST",
                "/api/thread/reply",
                {
                    "group": g1,
                    "root_event_id": root_post,
                    "content": "Agreed — ready for steward sign-off once the showcase links are checked.",
                    "seat": 3,
                },
            )

            # Seed DM activity for desktop Inbox and mobile Inbox

            seats = _api(port, "GET", "/api/seats")["seats"]
            cedar_pk = seats[1]["pubkey"]
            lumen_pk = seats[2]["pubkey"]
            dm1_res = _api(port, "POST", "/api/dm", {"pubkey": cedar_pk, "name": "Cedar · Builder", "seat": 0})
            dm1 = dm1_res.get("group") or dm1_res.get("group_id")
            _api(port, "POST", "/api/post", {"group": dm1, "content": "Desktop and mobile captures are ready for inspection.", "seat": 1})
            dm2_res = _api(port, "POST", "/api/dm", {"pubkey": lumen_pk, "name": "Lumen · Reviewer", "seat": 0})
            dm2 = dm2_res.get("group") or dm2_res.get("group_id")
            _api(port, "POST", "/api/post", {"group": dm2, "content": "Privacy scrub and responsive layout checks passed.", "seat": 2})

            # Pair mobile device for Maya · Steward, and send it a DM + @mention so Activity Inbox is populated
            ps = _api(port, "POST", "/api/phone/pair/start", {"seat": 0, "device_name": "Field-Phone"})
            pc = _api(port, "POST", "/api/phone/pair/claim", {"pair_code": ps["pair_code"], "device_name": "Field-Phone"})
            mob_token = pc["token"]
            mob_pk = pc["pubkey"]
            _api(port, "POST", "/api/join", {"group": g1, "seat": 4})
            _api(
                port,
                "POST",
                "/api/post",
                {
                    "group": g1,
                    "content": "@Field-Phone Carrier-agnostic sync and mobile Inbox are ready for review.",
                    "mentions": [mob_pk],
                    "seat": 2,
                },
            )
            dm_mob_res = _api(port, "POST", "/api/dm", {"pubkey": mob_pk, "name": "Field-Phone", "seat": 1})
            dm_mob = dm_mob_res.get("group") or dm_mob_res.get("group_id")
            _api(
                port,
                "POST",
                "/api/post",
                {"group": dm_mob, "content": "Desktop and mobile captures are ready for inspection.", "seat": 1},
            )

            # Ensure seat 0 (Maya · Steward) is the active desktop seat before opening browser
            _api(port, "POST", "/api/seat", {"op": "use", "n": 0})
            prof = tp / "chrome"
            prof.mkdir()
            proc = subprocess.Popen(
                [
                    browser,
                    "--headless=new",
                    "--no-sandbox",
                    "--disable-gpu",
                    f"--user-data-dir={prof}",
                    "--remote-debugging-port=0",
                    f"http://localhost:{port}/",
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            dt_file = prof / "DevToolsActivePort"
            for _ in range(50):
                if dt_file.is_file() and dt_file.read_text().strip():
                    break
                time.sleep(0.1)
            cdp_port = int(dt_file.read_text().splitlines()[0])
            targets = wait_http_json(f"http://localhost:{cdp_port}/json")
            page_target = next(t for t in targets if t.get("type") == "page")
            cdp = CdpClient(page_target["webSocketDebuggerUrl"])

            # (a) Buzz-style 3-column Desktop Inbox (left rail + middle Inbox + right conversation with NEW divider & hover bar)
            cdp.call("Emulation.setDeviceMetricsOverride", {"width": 1280, "height": 800, "deviceScaleFactor": 1, "mobile": False})
            _wait_js(
                cdp,
                "Boolean(document.querySelector('#inbox-open')) && Array.from(document.querySelectorAll('#channels-section li, #channels-section button')).some(el => (el.textContent || '').includes('release-review'))",
                desc="inbox button and release-review room in sidebar",
            )
            # Mark forest-mesh initial root post as seen, then switch to release-review so subsequent posts in forest-mesh become unread
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": """
                    (() => {
                      const fm = Array.from(document.querySelectorAll('#channels-section button')).find(el => (el.textContent || '').includes('forest-mesh'));
                      if (fm) fm.click();
                    })();
                    """
                },
            )
            _wait_js(
                cdp,
                "(document.querySelector('#room-name, h1, .room-head, main')?.textContent || '').includes('forest-mesh')",
                desc="forest-mesh initial read",
            )
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": """
                    (() => {
                      const rr = Array.from(document.querySelectorAll('#channels-section button')).find(el => (el.textContent || '').includes('release-review'));
                      if (rr) rr.click();
                    })();
                    """
                },
            )
            _wait_js(
                cdp,
                "(document.querySelector('#room-name, h1, .room-head, main')?.textContent || '').includes('release-review')",
                desc="switched to release-review",
            )
            # Now post unread messages in forest-mesh and DMs so rail pills, middle Inbox, and NEW divider are all populated
            _api(
                port,
                "POST",
                "/api/post",
                {
                    "group": g1,
                    "content": "Verified the 1 GiB resumable transfer suite and private-room SSE isolation.",
                    "seat": 1,
                },
            )
            _api(
                port,
                "POST",
                "/api/post",
                {
                    "group": g1,
                    "content": "@Maya Buzz-style 3-column Inbox, NEW divider, and SVG stroke icons are live on main.",
                    "seat": 2,
                },
            )
            # Post a real attachment in forest-mesh so Entities & details holds it while the timeline stays clean
            att_bytes = b"HyphaComms architecture notes: batch blob upload + clean timeline.\n"
            att_up = _api(
                port,
                "POST",
                "/api/blob",
                {
                    "group": g1,
                    "hex": att_bytes.hex(),
                    "name": "mesh-notes.txt",
                    "mime": "text/plain",
                    "seat": 1,
                },
            )
            _api(
                port,
                "POST",
                "/api/post",
                {
                    "group": g1,
                    "content": "Attached the updated mesh notes for review.",
                    "attachments": [
                        {
                            "hash": att_up["blob_hash"],
                            "name": "mesh-notes.txt",
                            "size": len(att_bytes),
                            "mime": "text/plain",
                        }
                    ],
                    "seat": 1,
                },
            )
            _api(port, "POST", "/api/post", {"group": dm1, "content": "Desktop and mobile captures are ready for inspection.", "seat": 1})
            _api(port, "POST", "/api/post", {"group": dm2, "content": "Privacy scrub and responsive layout checks passed.", "seat": 2})
            # Reload with unread > 0 to capture the clean Inbox landing state
            cdp.call("Runtime.evaluate", {"expression": "location.reload();"})
            time.sleep(0.8)
            _wait_js(
                cdp,
                "Boolean(document.querySelector('#inbox-badge') && !document.querySelector('#inbox-badge').hidden) && Array.from(document.querySelectorAll('#inbox-activity .inbox-row')).some(el => (el.textContent || '').includes('forest-mesh'))",
                desc="Inbox landing with unread badge and populated Inbox list",
            )
            time.sleep(0.3)
            _capture(cdp, out_dir / "09-buzz-inbox-desktop.png")

            # (a2) 1:1 DM titled with the other participant's name (Cedar · Builder)
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": """
                    (() => {
                      const target = Array.from(document.querySelectorAll('#dms-section button')).find(el => (el.textContent || '').includes('Cedar · Builder'));
                      if (target) target.click();
                    })();
                    """
                },
            )
            _wait_js(
                cdp,
                "(document.querySelector('#room-name, h1, .room-head, main')?.textContent || '').includes('Cedar · Builder') && (document.querySelector('#posts')?.textContent || '').includes('Desktop and mobile captures are ready for inspection')",
                desc="1:1 DM titled with other participant's name",
            )
            time.sleep(0.3)
            _capture(cdp, out_dir / "11-dm-other-name-desktop.png")

            # (b) Clean 2-column full conversation view (click rail room to close middle Inbox)
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": """
                    (() => {
                      const target = Array.from(document.querySelectorAll('#channels-section button')).find(el => (el.textContent || '').includes('forest-mesh'));
                      if (target) target.click();
                    })();
                    """
                },
            )
            _wait_js(
                cdp,
                "(document.querySelector('#room-name, h1, .room-head, main')?.textContent || '').includes('forest-mesh') && Array.from(document.querySelectorAll('#posts button')).some(b => /2 thread/i.test(b.textContent || ''))",
                desc="forest-mesh active in clean 2-column view",
            )
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": """
                    (() => {
                      const tbtn = Array.from(document.querySelectorAll('#posts button')).find(b => /2 thread/i.test(b.textContent || ''));
                      if (tbtn) tbtn.click();
                    })();
                    """
                },
            )
            _wait_js(
                cdp,
                "(document.querySelector('#posts')?.textContent || '').includes('Side thread keeps verification notes tidy')",
                desc="expanded side thread replies",
            )
            time.sleep(0.3)
            _capture(cdp, out_dir / "10-clean-conversation-desktop.png")

            # (b2) Entities & details drawer holding attachments
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": """
                    (() => {
                      const closeBtn = Array.from(document.querySelectorAll('#posts button')).find(b => (b.textContent || '').trim() === 'Close');
                      if (closeBtn) closeBtn.click();
                      document.querySelector('#members-toggle')?.click();
                    })();
                    """
                },
            )
            _wait_js(
                cdp,
                "document.querySelector('#members-toggle')?.getAttribute('aria-expanded') === 'true' && (document.querySelector('#members')?.textContent || '').includes('mesh-notes.txt')",
                desc="Entities & details drawer open with mesh-notes.txt attachment",
            )
            time.sleep(0.3)
            _capture(cdp, out_dir / "12-entities-attachments-desktop.png")

            # (b) Writing Intelligence inline correction / sentence repair in action
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": """
                    (() => {
                      localStorage.setItem('hc.writing', JSON.stringify({enabled:true, word:true, sentence:true, ghost:true, timing:'pause', pauseMs:400}));
                      location.reload();
                    })();
                    """
                },
            )
            time.sleep(0.8)
            _wait_js(
                cdp,
                "Array.from(document.querySelectorAll('#channels-section li, #channels-section button')).some(el => (el.textContent || '').includes('forest-mesh'))",
                desc="forest-mesh room after reload",
            )
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": """
                    (() => {
                      const target = Array.from(document.querySelectorAll('#channels-section button')).find(el => (el.textContent || '').includes('forest-mesh'));
                      if (target) target.click();
                    })();
                    """
                },
            )
            _wait_js(
                cdp,
                "(() => { const ta = document.querySelector('#composer textarea[name=\"content\"]'); const form = document.querySelector('#composer'); return Boolean(ta && form && !form.hidden); })()",
                desc="visible composer textarea in forest-mesh",
            )
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": """
                    (() => {
                      const ta = document.querySelector('#composer textarea[name="content"]');
                      ta.focus();
                      ta.value = 'Teh sovereign node syncs cleanly witout a central relay.';
                      ta.dispatchEvent(new Event('input', { bubbles: true }));
                    })();
                    """
                },
            )
            _wait_js(
                cdp,
                "(document.querySelector('#composer')?.textContent || '').includes('Spelling 2')",
                desc="Writing Intelligence Spelling 2 pill",
            )
            time.sleep(0.3)
            _capture(cdp, out_dir / "06-writing-intelligence.png")

            # (d) Settings modal -> Experiments drawer + Pocket Listen (Kokoro)
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": """
                    (() => {
                      const dlg = document.querySelector('#settings-modal');
                      if (dlg && !dlg.open && typeof dlg.showModal === 'function') dlg.showModal();
                      const expNav = Array.from(document.querySelectorAll('#settings-modal button')).find(b => /Experimental Features/i.test(b.textContent || ''));
                      if (expNav) expNav.click();
                      const sum = Array.from(document.querySelectorAll('#settings-modal summary')).find(b => /Experiments/i.test(b.textContent || ''));
                      if (sum) {
                        const det = sum.closest('details');
                        if (det) det.open = true;
                        else sum.click();
                      }
                    })();
                    """
                },
            )
            _wait_js(
                cdp,
                "Boolean(document.querySelector('#settings-modal')?.open) && (document.querySelector('#settings-modal')?.textContent || '').includes('Pocket Listen (Kokoro TTS)')",
                desc="Experiments drawer with Pocket Listen inside Settings modal",
            )
            time.sleep(0.3)
            _capture(cdp, out_dir / "08-experiments-listen.png")

            # (c) Populated mobile Activity Inbox
            cdp.call("Emulation.setDeviceMetricsOverride", {"width": 390, "height": 844, "deviceScaleFactor": 2, "mobile": True})
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": f"localStorage.setItem('hypha_mobile_token', {json.dumps(mob_token)}); location.href = '/mobile';"
                },
            )
            time.sleep(0.8)
            _wait_js(
                cdp,
                "Boolean(document.querySelector('.tab-btn[data-tab=\"inbox\"]'))",
                desc="mobile inbox tab button",
            )
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": "document.querySelector('.tab-btn[data-tab=\"inbox\"]').click();"
                },
            )
            _wait_js(
                cdp,
                "(document.body.textContent || '').includes('Desktop and mobile captures are ready for inspection')",
                desc="populated mobile Activity Inbox",
            )
            time.sleep(0.3)
            _capture(cdp, out_dir / "07-mobile-inbox.png")
            cdp.sock.close()
        finally:
            if proc:
                proc.terminate()
                proc.wait(timeout=5)
            demo.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Seed an isolated HyphaComms demo and capture showcase screenshots.")
    parser.add_argument("--repo", type=Path, default=Path("."), help="Path to HyphaComms checkout")
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parents[1] / "screenshots", help="Output directory")
    args = parser.parse_args()
    seed_and_capture(args.repo.resolve(), args.out.resolve())
    print("Seeded demo and captured Edition 4 screenshots cleanly.")


if __name__ == "__main__":
    main()
