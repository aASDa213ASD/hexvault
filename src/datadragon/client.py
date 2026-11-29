from __future__ import annotations

import json
import logging
import ssl
import urllib.request
from functools import lru_cache
from typing import Any

from src.datadragon.endpoints import Endpoint

logger = logging.getLogger(__name__)


def get_image_url(lol_game_data_path: str | None) -> str | None:
    if not lol_game_data_path:
        return None
    
    path = lol_game_data_path.lower().replace("/lol-game-data/assets/", "")
    return f"https://raw.communitydragon.org/latest/plugins/rcp-be-lol-game-data/global/default/{path}"


def get_icon_url(icon_id: int | None) -> str | None:
    if icon_id is None:
        return None
    
    return (
        "https://raw.communitydragon.org/latest/plugins/rcp-be-lol-game-data/"
        f"global/default/v1/profile-icons/{icon_id}.jpg"
    )


def get_rank_icon_url(tier: str) -> str:
    return (
        "https://raw.communitydragon.org/latest/plugins/rcp-fe-lol-static-assets/"
        f"global/default/images/ranked-mini-crests/{tier}.svg"
    )


def _fetch_json(url: str | Endpoint) -> Any:
    if isinstance(url, Endpoint):
        url = url.value
    
    context = ssl._create_unverified_context()
    req = urllib.request.Request(
        url=url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json,text/plain,*/*",
        },
    )
    
    with urllib.request.urlopen(req, context=context, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


@lru_cache(maxsize=1)
def get_skins_map() -> dict:
    try:
        data = _fetch_json(Endpoint.SKINS)
        if isinstance(data, dict):
            return _index_skins(data)
    except Exception:
        logger.exception("Failed to load CommunityDragon skin metadata")
        return {}
    return {}


def _index_skins(data: dict) -> dict:
    """Index CDragon skin records by the ID returned by LCU inventory."""
    indexed = {}
    if not data:
        return indexed
    records = data.values() if all(isinstance(value, dict) for value in data.values()) else data
    for skin in records:
        if not isinstance(skin, dict):
            continue
        skin_id = skin.get("id") or skin.get("skinId") or skin.get("itemId")
        if skin_id is not None:
            indexed[str(skin_id)] = skin
        for key in ("id", "skinId", "itemId"):
            nested_id = skin.get(key)
            if nested_id is not None:
                indexed[str(nested_id)] = skin
    # Keep original string keys as a fallback for alternate CDragon schemas.
    indexed.update({str(key): value for key, value in data.items() if isinstance(value, dict)})
    return indexed


@lru_cache(maxsize=1)
def get_champions_map() -> dict:
    try:
        data = _fetch_json(Endpoint.CHAMPIONS)
        if isinstance(data, list):
            return {
                champion["id"]: champion
                for champion in data
                if isinstance(champion, dict) and "id" in champion
            }
    except Exception:
        logger.exception("Failed to load CommunityDragon champion metadata")
        return {}
    return {}
