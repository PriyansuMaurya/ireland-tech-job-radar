"""Shared helpers: HTTP, text, dates, JSON storage. Standard library only."""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import tempfile
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
)
UTC = dt.timezone.utc


def now_utc() -> dt.datetime:
    return dt.datetime.now(UTC)


def iso(d: dt.datetime | None = None) -> str:
    d = d or now_utc()
    if d.tzinfo is None:
        d = d.replace(tzinfo=UTC)
    return d.astimezone(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_iso(value: str | None) -> dt.datetime | None:
    if not value:
        return None
    if isinstance(value, dt.datetime):
        return value if value.tzinfo else value.replace(tzinfo=UTC)
    s = str(value).strip()
    if not s:
        return None
    try:
        s2 = s.replace("Z", "+00:00")
        d = dt.datetime.fromisoformat(s2)
        if d.tzinfo is None:
            d = d.replace(tzinfo=UTC)
        return d.astimezone(UTC)
    except ValueError:
        pass
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%d/%m/%Y", "%d %b %Y", "%d %B %Y", "%b %d, %Y", "%B %d, %Y"):
        try:
            return dt.datetime.strptime(s[: len(fmt) + 4], fmt).replace(tzinfo=UTC)
        except ValueError:
            continue
    return None


def age_hours(value: str | None, ref: dt.datetime | None = None) -> float | None:
    d = parse_iso(value)
    if not d:
        return None
    ref = ref or now_utc()
    return max(0.0, (ref - d).total_seconds() / 3600.0)


def norm_space(s: str | None) -> str:
    return re.sub(r"\s+", " ", (s or "")).strip()


def strip_accents(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def slug(s: str | None) -> str:
    s = strip_accents(s or "").lower()
    s = re.sub(r"&", " and ", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "unknown"


def lower_norm(s: str | None) -> str:
    return norm_space(strip_accents(s or "").lower())


def truncate(s: str | None, n: int = 400) -> str:
    s = norm_space(s)
    return s if len(s) <= n else s[: n - 1].rstrip() + "..."


class _TextExtractor(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "template", "head"}
    BLOCK = {
        "p", "div", "br", "li", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6",
        "tr", "td", "th", "section", "article", "header", "footer", "blockquote",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self._skip = 0

    def handle_starttag(self, tag: str, attrs) -> None:
        tag = tag.lower()
        if tag in self.SKIP:
            self._skip += 1
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in self.SKIP and self._skip:
            self._skip -= 1
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if not self._skip:
            self.parts.append(data)


def html_to_text(s: str | None) -> str:
    if not s:
        return ""
    s = html.unescape(html.unescape(s))
    parser = _TextExtractor()
    try:
        parser.feed(s)
    except Exception:
        return norm_space(re.sub(r"<[^>]+>", " ", s))
    text = "".join(parser.parts)
    text = text.replace("\xa0", " ").replace("\u2019", "'").replace("\u2013", "-").replace("\u2014", "-")
    lines = [norm_space(line) for line in text.splitlines()]
    # Remove common empty/boilerplate-only lines while keeping paragraph breaks.
    out: list[str] = []
    for line in lines:
        if line:
            out.append(line)
        elif out and out[-1] != "":
            out.append("")
    return "\n".join(out).strip()


def extract_jsonld_blocks(html_text: str) -> list[dict]:
    blocks: list[dict] = []
    for m in re.finditer(
        r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        html_text or "",
        re.S | re.I,
    ):
        raw = m.group(1).strip()
        raw = html.unescape(raw)
        try:
            data = json.loads(raw)
        except Exception:
            continue
        items = data if isinstance(data, list) else [data]
        for item in items:
            if not isinstance(item, dict):
                continue
            if "@graph" in item and isinstance(item["@graph"], list):
                blocks.extend(x for x in item["@graph"] if isinstance(x, dict))
            blocks.append(item)
    return blocks


def meta_content(html_text: str, *names: str) -> str:
    for name in names:
        pats = [
            rf'<meta[^>]+(?:property|name)=["\']{re.escape(name)}["\'][^>]+content=["\']([^"\']*)["\']',
            rf'<meta[^>]+content=["\']([^"\']*)["\'][^>]+(?:property|name)=["\']{re.escape(name)}["\']',
        ]
        for pat in pats:
            m = re.search(pat, html_text or "", re.I)
            if m:
                return norm_space(html.unescape(m.group(1)))
    return ""


def make_request(url: str, method: str = "GET", data: bytes | None = None, headers: dict | None = None, timeout: int = 25):
    h = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-IE,en;q=0.9",
    }
    if headers:
        h.update(headers)
    return urllib.request.Request(url, data=data, headers=h, method=method)


def http_fetch(url: str, method: str = "GET", data: bytes | None = None, headers: dict | None = None, timeout: int = 25, retries: int = 1) -> dict:
    """Fetch a URL. Returns dict(status, ok, text, final_url, error, fetched_at)."""
    last_err = ""
    for attempt in range(retries + 1):
        try:
            req = make_request(url, method=method, data=data, headers=headers, timeout=timeout)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
                status = getattr(resp, "status", 200)
                final_url = resp.geturl()
            charset = "utf-8"
            ctype = ""
            try:
                ctype = resp.headers.get_content_charset() or "utf-8"
                charset = ctype
            except Exception:
                pass
            text = raw.decode(charset, errors="replace")
            return {
                "status": status, "ok": 200 <= status < 300, "text": text,
                "final_url": final_url, "error": "", "fetched_at": iso(),
            }
        except urllib.error.HTTPError as e:
            last_err = f"HTTP {e.code}"
            status = e.code
            if status not in (429, 500, 502, 503, 504) or attempt >= retries:
                return {"status": status, "ok": False, "text": "", "final_url": url, "error": last_err, "fetched_at": iso()}
            time.sleep(1.5 * (attempt + 1))
        except Exception as e:  # network errors, timeouts, TLS
            last_err = f"{type(e).__name__}: {e}"
            if attempt >= retries:
                return {"status": 0, "ok": False, "text": "", "final_url": url, "error": last_err, "fetched_at": iso()}
            time.sleep(1.0 * (attempt + 1))
    return {"status": 0, "ok": False, "text": "", "final_url": url, "error": last_err, "fetched_at": iso()}


def http_json(url: str, method: str = "GET", payload=None, timeout: int = 25, retries: int = 1) -> dict:
    data = None
    headers = {"Accept": "application/json"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    return http_fetch(url, method=method, data=data, headers=headers, timeout=timeout, retries=retries)


def load_json(path: str, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: str, data) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".tmp-", dir=os.path.dirname(os.path.abspath(path)))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False, sort_keys=False)
            f.write("\n")
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def domain_of(url: str) -> str:
    try:
        return urllib.parse.urlparse(url).netloc.lower().replace("www.", "")
    except Exception:
        return ""


def md_escape(s: str | None) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()
